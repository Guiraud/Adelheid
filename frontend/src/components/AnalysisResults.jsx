import React from 'react'
import { exportAsJSON, exportAsText } from '../services/storage'

function AnalysisResults({ results }) {
  const getSeverityBadge = (severity) => {
    const className = `badge badge-${severity}`
    const labels = { high: 'Élevé', medium: 'Moyen', low: 'Faible' }
    return <span className={className}>{labels[severity] || severity}</span>
  }

  const getScoreColor = (score) => {
    if (score >= 70) return 'var(--success)'
    if (score >= 40) return 'var(--warning)'
    return 'var(--accent)'
  }

  return (
    <div>
      {/* Export buttons and metadata */}
      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: '15px',
        flexWrap: 'wrap',
        gap: '10px'
      }}>
        <div style={{ fontSize: '0.85rem', color: 'var(--text-light)' }}>
          {results.provider && (
            <span>
              Modèle: {results.provider.model || results.provider.provider}
            </span>
          )}
          {results.cached && (
            <span style={{
              marginLeft: '10px',
              padding: '2px 8px',
              backgroundColor: 'var(--success)',
              color: 'white',
              borderRadius: '4px',
              fontSize: '0.75rem'
            }}>
              ⚡ Depuis cache
            </span>
          )}
        </div>

        <div style={{ display: 'flex', gap: '10px' }}>
          <button
            className="btn"
            onClick={() => exportAsText(results)}
            style={{
              backgroundColor: 'var(--secondary)',
              color: 'white',
              padding: '8px 16px',
              fontSize: '0.85rem'
            }}
          >
            📄 Exporter TXT
          </button>
          <button
            className="btn"
            onClick={() => exportAsJSON(results)}
            style={{
              backgroundColor: 'var(--primary)',
              color: 'white',
              padding: '8px 16px',
              fontSize: '0.85rem'
            }}
          >
            💾 Exporter JSON
          </button>
        </div>
      </div>

      {/* Score global */}
      <div className="score-display" style={{ background: `linear-gradient(135deg, ${getScoreColor(results.overall_score)} 0%, ${getScoreColor(results.overall_score)}dd 100%)` }}>
        <h2>Score de qualité argumentative</h2>
        <div className="score-number">{results.overall_score}/100</div>
        <p>{results.summary}</p>
      </div>

      <div className="grid">
        {/* Sophismes */}
        <div className="card">
          <h2 style={{ color: 'var(--accent)' }}>
            Sophismes détectés ({results.fallacies.length})
          </h2>
          {results.fallacies.length === 0 ? (
            <p style={{ color: 'var(--text-light)' }}>Aucun sophisme détecté</p>
          ) : (
            results.fallacies.map((fallacy, index) => (
              <div key={index} className="detection-item">
                <h4>
                  {fallacy.type}
                  {fallacy.severity && getSeverityBadge(fallacy.severity)}
                </h4>
                <p>{fallacy.description}</p>
                {fallacy.excerpt && (
                  <div className="excerpt">"{fallacy.excerpt}"</div>
                )}
                <p style={{ fontSize: '0.9rem', marginTop: '10px' }}>
                  {fallacy.explanation}
                </p>
              </div>
            ))
          )}
        </div>

        {/* Biais cognitifs */}
        <div className="card">
          <h2 style={{ color: 'var(--warning)' }}>
            Biais cognitifs ({results.cognitive_biases.length})
          </h2>
          {results.cognitive_biases.length === 0 ? (
            <p style={{ color: 'var(--text-light)' }}>Aucun biais cognitif détecté</p>
          ) : (
            results.cognitive_biases.map((bias, index) => (
              <div key={index} className="detection-item">
                <h4>{bias.type}</h4>
                <p>{bias.description}</p>
                {bias.excerpt && (
                  <div className="excerpt">"{bias.excerpt}"</div>
                )}
                <p style={{ fontSize: '0.9rem', marginTop: '10px' }}>
                  {bias.explanation}
                </p>
              </div>
            ))
          )}
        </div>

        {/* Stratégies de persuasion */}
        <div className="card">
          <h2 style={{ color: 'var(--secondary)' }}>
            Stratégies de persuasion ({results.persuasive_strategies.length})
          </h2>
          {results.persuasive_strategies.length === 0 ? (
            <p style={{ color: 'var(--text-light)' }}>Aucune stratégie manipulatrice détectée</p>
          ) : (
            results.persuasive_strategies.map((strategy, index) => (
              <div key={index} className="detection-item">
                <h4>{strategy.type}</h4>
                <p>{strategy.description}</p>
                {strategy.excerpt && (
                  <div className="excerpt">"{strategy.excerpt}"</div>
                )}
                <p style={{ fontSize: '0.9rem', marginTop: '10px' }}>
                  {strategy.explanation}
                </p>
              </div>
            ))
          )}
        </div>
      </div>

      {/* Recommandations */}
      {results.recommendations && results.recommendations.length > 0 && (
        <div className="card" style={{ marginTop: '20px' }}>
          <h2 style={{ color: 'var(--success)' }}>Recommandations</h2>
          <ul style={{ paddingLeft: '20px' }}>
            {results.recommendations.map((rec, index) => (
              <li key={index} style={{ marginBottom: '8px' }}>{rec}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

export default AnalysisResults
