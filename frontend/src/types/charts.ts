/** Candle from backend (Binance normalized). */
export interface Candle {
  timestamp: number
  open: number
  high: number
  low: number
  close: number
  volume: number
}

/** Shape from backend (see docs/smc-notes.md). */
export interface ChartShape {
  type: 'rectangle' | 'line' | 'marker'
  timeframe: string
  symbol: string
  t0: number
  t1: number
  p0: number
  p1: number
  meta: { type?: string; side?: string; label?: string }
}

export interface TimeframeData {
  candles: Candle[]
  shapes: ChartShape[]
}

export interface ChartsResponse {
  '4h': TimeframeData
  '15m': TimeframeData
}
