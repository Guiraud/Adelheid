import React from 'react'

function AnalysisInput({
  text,
  setText,
  language,
  setLanguage,
  provider,
  setProvider,
  providers,
  loading,
  onAnalyze,
  onClear
}) {
  return (
    <div className="card">
      <h2>Texte à analyser</h2>

      <div style={{ display: 'flex', gap: '20px', marginBottom: '15px', flexWrap: 'wrap' }}>
        <div className="language-selector">
          <label htmlFor="language">Langue : </label>
          <select
            id="language"
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
            disabled={loading}
          >
            <option value="fr">Français</option>
            <option value="en">English</option>
          </select>
        </div>

        <div className="language-selector">
          <label htmlFor="provider">Modèle LLM : </label>
          <select
            id="provider"
            value={provider || ''}
            onChange={(e) => setProvider(e.target.value)}
            disabled={loading}
          >
            {Object.entries(providers).map(([key, info]) => (
              <option key={key} value={key}>
                {info.display_name || key} {info.is_local ? '(Local)' : ''}
              </option>
            ))}
          </select>
        </div>
      </div>

      <textarea
        className="textarea"
        placeholder="Collez ici un discours, un débat ou un texte politique à analyser..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        disabled={loading}
      />

      <div style={{ marginTop: '15px', display: 'flex', gap: '10px' }}>
        <button
          className="btn btn-primary"
          onClick={onAnalyze}
          disabled={loading || !text.trim()}
        >
          {loading ? 'Analyse en cours...' : 'Analyser'}
        </button>

        <button
          className="btn"
          onClick={onClear}
          disabled={loading}
          style={{ backgroundColor: 'var(--border)', color: 'var(--text)' }}
        >
          Effacer
        </button>
      </div>

      <div style={{ marginTop: '15px', fontSize: '0.9rem', color: 'var(--text-light)' }}>
        <p>
          Adelheid détectera automatiquement :
          les sophismes logiques, les biais cognitifs et les stratégies de persuasion manipulatrices.
        </p>
      </div>
    </div>
  )
}

export default AnalysisInput
