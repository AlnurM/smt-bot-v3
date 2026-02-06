import {
  type IChartApi,
  type ISeriesApi,
  CandlestickSeries,
  createChart,
} from 'lightweight-charts'
import { useCallback, useEffect, useRef } from 'react'
import type { Candle, ChartShape, ChartsResponse } from '../types/charts'
import { API_BASE_URL } from '../config'

const POLL_MS = 30_000

function candleToChart(c: Candle) {
  return {
    time: Math.floor(c.timestamp / 1000) as unknown as string,
    open: c.open,
    high: c.high,
    low: c.low,
    close: c.close,
  }
}

interface ChartPanelProps {
  timeframe: '4h' | '15m'
}

export function ChartPanel({ timeframe }: ChartPanelProps) {
  const containerRef = useRef<HTMLDivElement>(null)
  const chartRef = useRef<IChartApi | null>(null)
  const seriesRef = useRef<ISeriesApi<'Candlestick'> | null>(null)
  const priceLineRefs = useRef<ReturnType<ISeriesApi<'Candlestick'>['createPriceLine']>[]>([])

  const fetchAndUpdate = useCallback(async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/api/charts?limit=100`)
      if (!res.ok) return
      const data: ChartsResponse = await res.json()
      const { candles, shapes } = data[timeframe]
      const chart = chartRef.current
      const series = seriesRef.current
      if (!chart || !series) return
      const chartData = candles.map(candleToChart)
      series.setData(chartData)
      // Draw shapes as price lines (horizontal). Rectangle → two lines at p0, p1.
      priceLineRefs.current.forEach((pl) => { try { series.removePriceLine(pl) } catch { /* ignore */ } })
      priceLineRefs.current = []
      shapes.forEach((s: ChartShape) => {
        if (s.type === 'line' && s.p0 === s.p1) {
          const pl = series.createPriceLine({ price: s.p0, lineWidth: 1, lineStyle: 2 })
          priceLineRefs.current.push(pl)
        } else if (s.type === 'rectangle') {
          priceLineRefs.current.push(series.createPriceLine({ price: s.p0, lineWidth: 1, lineStyle: 2 }))
          priceLineRefs.current.push(series.createPriceLine({ price: s.p1, lineWidth: 1, lineStyle: 2 }))
        }
      })
    } catch {
      // ignore
    }
  }, [timeframe])

  useEffect(() => {
    if (!containerRef.current) return
    const chart = createChart(containerRef.current, {
      layout: { background: { color: '#1a1a1a' }, textColor: '#ccc' },
      grid: { vertLines: { color: '#333' }, horzLines: { color: '#333' } },
      width: containerRef.current.clientWidth,
      height: 300,
      timeScale: { timeVisible: true, secondsVisible: false },
    })
    const candleSeries = chart.addSeries(CandlestickSeries, {
      upColor: '#26a69a',
      downColor: '#ef5350',
      borderVisible: true,
    })
    chartRef.current = chart
    seriesRef.current = candleSeries
    void fetchAndUpdate()
    const t = setInterval(fetchAndUpdate, POLL_MS)
    return () => {
      clearInterval(t)
      chart.remove()
      chartRef.current = null
      seriesRef.current = null
    }
  }, [fetchAndUpdate])

  return (
    <div
      ref={containerRef}
      className="chart-container"
      style={{ width: '100%', minHeight: 300 }}
    />
  )
}
