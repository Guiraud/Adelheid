import { useState, useEffect } from 'react'
import { analyzeText, getProviders, getExamples } from './services/api'
import { saveToHistory } from './services/storage'
import AnalysisInput from './components/AnalysisInput'
import AnalysisResults from './components/AnalysisResults'

function App() {
  const [text, setText] = useState('')
  const [language, setLanguage] = useState('fr')
  const [provider, setProvider] = useState(null)
  const [providers, setProviders] = useState({})
  const [examples, setExamples] = useState([])
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)

  // Load available providers and examples on mount
  useEffect(() => {
    const loadData = async () => {
      // Load providers
      const providersData = await getProviders()
      setProviders(providersData.providers || {})
      if (providersData.current) {
        setProvider(providersData.current)
      }

      // Load examples
      const examplesData = await getExamples()
      setExamples(examplesData)
    }
    loadData()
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

      // Save to history
      saveToHistory(data)

      // Scroll to results
      setTimeout(() => {
        const resultsElement = document.getElementById('results')
        if (resultsElement) {
          resultsElement.scrollIntoView({ behavior: 'smooth', block: 'start' })
        }
      }, 100)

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

  const handleLoadExample = (example) => {
    setText(example.text)
    setLanguage(example.language)
    setResults(null)
    setError(null)
  }

  return (
    <div className="container">
      <header className="header">
        <h1>🧠 Adelheid</h1>
        <p>Détection de sophismes, biais cognitifs et rhétorique manipulatrice</p>
        <p style={{ fontSize: '0.9rem', opacity: 0.9, marginTop: '10px' }}>
          Analysez les discours politiques pour identifier les manipulations rhétoriques
        </p>
      </header>

      {/* Examples quick load */}
      {examples.length > 0 && !results && (
        <div className="card">
          <h3>💡 Exemples à essayer</h3>
          <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap', marginTop: '10px' }}>
            {examples.map((example, index) => (
              <button
                key={index}
                className="btn"
                onClick={() => handleLoadExample(example)}
                style={{
                  backgroundColor: 'var(--bg)',
                  color: 'var(--text)',
                  border: '2px solid var(--border)',
                  padding: '8px 16px',
                  fontSize: '0.85rem'
                }}
              >
                {example.title}
              </button>
            ))}
          </div>
        </div>
      )}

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
          <h3 style={{ color: 'var(--accent)' }}>❌ Erreur</h3>
          <p>{error}</p>
        </div>
      )}

      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Analyse en cours avec {provider}...</p>
          <p style={{ fontSize: '0.85rem', color: 'var(--text-light)' }}>
            Cela peut prendre quelques secondes
          </p>
        </div>
      )}

      {results && !loading && (
        <div id="results">
          <AnalysisResults results={results} />
        </div>
      )}

      {/* Footer */}
      <footer style={{
        marginTop: '60px',
        padding: '20px',
        textAlign: 'center',
        fontSize: '0.85rem',
        color: 'var(--text-light)',
        borderTop: '1px solid var(--border)'
      }}>
        <p>
          <strong>Adelheid</strong> - Projet open-source pour la transparence démocratique
        </p>
        <p style={{ marginTop: '10px' }}>
          <a href="https://github.com/Guiraud/Adelheid" target="_blank" rel="noopener noreferrer" style={{ color: 'var(--secondary)', textDecoration: 'none' }}>
            GitHub
          </a>
          {' | '}
          <a href="/docs" target="_blank" rel="noopener noreferrer" style={{ color: 'var(--secondary)', textDecoration: 'none' }}>
            API Docs
          </a>
        </p>
        <p style={{ marginTop: '10px', fontSize: '0.75rem' }}>
          "Democracy dies in rhetorical fog — let's clear the air."
        </p>
      </footer>
    </div>
  )
}

export default App
