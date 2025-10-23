import { useState, useEffect } from 'react'
import { analyzeText, getProviders } from './services/api'
import AnalysisInput from './components/AnalysisInput'
import AnalysisResults from './components/AnalysisResults'

function App() {
  const [text, setText] = useState('')
  const [language, setLanguage] = useState('fr')
  const [provider, setProvider] = useState(null)
  const [providers, setProviders] = useState({})
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)

  // Load available providers on mount
  useEffect(() => {
    const loadProviders = async () => {
      const data = await getProviders()
      setProviders(data.providers || {})
      // Set default provider to current from backend
      if (data.current) {
        setProvider(data.current)
      }
    }
    loadProviders()
  }, [])

  const handleAnalyze = async () => {
    if (!text.trim() || text.trim().length < 10) {
      setError('Veuillez entrer au moins 10 caractères de texte.')
      return
    }

    setLoading(true)
    setError(null)
    setResults(null)

    try {
      const data = await analyzeText(text, language, provider)
      setResults(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const handleClear = () => {
    setText('')
    setResults(null)
    setError(null)
  }

  return (
    <div className="container">
      <header className="header">
        <h1>Adelheid</h1>
        <p>Détection de sophismes, biais cognitifs et rhétorique manipulatrice</p>
      </header>

      <AnalysisInput
        text={text}
        setText={setText}
        language={language}
        setLanguage={setLanguage}
        provider={provider}
        setProvider={setProvider}
        providers={providers}
        loading={loading}
        onAnalyze={handleAnalyze}
        onClear={handleClear}
      />

      {error && (
        <div className="card" style={{ borderLeft: '4px solid var(--accent)' }}>
          <h3 style={{ color: 'var(--accent)' }}>Erreur</h3>
          <p>{error}</p>
        </div>
      )}

      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Analyse en cours...</p>
        </div>
      )}

      {results && !loading && (
        <AnalysisResults results={results} />
      )}
    </div>
  )
}

export default App
