import { ChartPanel } from './components/ChartPanel'
import { ShareToTelegram } from './components/ShareToTelegram'
import './App.css'

function App() {
  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>SMT-Bot v3</h1>
        <p>4H bias · 15m entries</p>
        <ShareToTelegram />
      </header>
      <main className="dashboard-main">
        <section className="chart-panel" aria-label="4H direction">
          <h2>4H — Direction / Bias</h2>
          <ChartPanel timeframe="4h" />
        </section>
        <section className="chart-panel" aria-label="15m entry">
          <h2>15m — Entry / SL · TP</h2>
          <ChartPanel timeframe="15m" />
        </section>
      </main>
    </div>
  )
}

export default App
