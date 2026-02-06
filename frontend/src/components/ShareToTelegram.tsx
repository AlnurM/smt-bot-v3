import { useState } from 'react'
import html2canvas from 'html2canvas'
import { API_BASE_URL } from '../config'

export function ShareToTelegram() {
  const [status, setStatus] = useState<'idle' | 'capturing' | 'sending' | 'ok' | 'error'>('idle')

  const handleClick = async () => {
    const el = document.querySelector('.dashboard')
    if (!el || !(el instanceof HTMLElement)) {
      setStatus('error')
      return
    }
    setStatus('capturing')
    try {
      const canvas = await html2canvas(el, { useCORS: true, logging: false })
      const blob = await new Promise<Blob | null>((res) => canvas.toBlob(res, 'image/png'))
      if (!blob) {
        setStatus('error')
        return
      }
      setStatus('sending')
      const form = new FormData()
      form.append('file', blob, 'screenshot.png')
      const res = await fetch(`${API_BASE_URL}/api/share-screenshot`, {
        method: 'POST',
        body: form,
      })
      const data = await res.json().catch(() => ({}))
      setStatus(data.ok ? 'ok' : 'error')
    } catch {
      setStatus('error')
    }
  }

  return (
    <div style={{ marginTop: '0.5rem' }}>
      <button
        type="button"
        onClick={handleClick}
        disabled={status === 'capturing' || status === 'sending'}
      >
        {status === 'idle' && 'Share to Telegram'}
        {status === 'capturing' && 'Capturing…'}
        {status === 'sending' && 'Sending…'}
        {status === 'ok' && 'Sent'}
        {status === 'error' && 'Failed'}
      </button>
    </div>
  )
}
