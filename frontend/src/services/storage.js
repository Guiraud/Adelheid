/**
 * LocalStorage service for managing analysis history
 */

const HISTORY_KEY = 'adelheid_history';
const MAX_HISTORY_ITEMS = 50;

export const saveToHistory = (analysis) => {
  try {
    const history = getHistory();
    const newItem = {
      id: Date.now(),
      timestamp: new Date().toISOString(),
      text: analysis.text.substring(0, 200) + (analysis.text.length > 200 ? '...' : ''),
      fullText: analysis.text,
      summary: analysis.summary,
      score: analysis.overall_score,
      language: analysis.language || 'fr',
      provider: analysis.provider?.provider || 'unknown',
      fallaciesCount: analysis.fallacies?.length || 0,
      biasesCount: analysis.cognitive_biases?.length || 0,
      strategiesCount: analysis.persuasive_strategies?.length || 0,
      fullAnalysis: analysis
    };

    history.unshift(newItem);

    // Keep only last MAX_HISTORY_ITEMS
    const trimmedHistory = history.slice(0, MAX_HISTORY_ITEMS);

    localStorage.setItem(HISTORY_KEY, JSON.stringify(trimmedHistory));
    return newItem;
  } catch (error) {
    console.error('Failed to save to history:', error);
    return null;
  }
};

export const getHistory = () => {
  try {
    const data = localStorage.getItem(HISTORY_KEY);
    return data ? JSON.parse(data) : [];
  } catch (error) {
    console.error('Failed to load history:', error);
    return [];
  }
};

export const getHistoryItem = (id) => {
  const history = getHistory();
  return history.find(item => item.id === id);
};

export const deleteHistoryItem = (id) => {
  try {
    const history = getHistory();
    const filtered = history.filter(item => item.id !== id);
    localStorage.setItem(HISTORY_KEY, JSON.stringify(filtered));
    return true;
  } catch (error) {
    console.error('Failed to delete history item:', error);
    return false;
  }
};

export const clearHistory = () => {
  try {
    localStorage.removeItem(HISTORY_KEY);
    return true;
  } catch (error) {
    console.error('Failed to clear history:', error);
    return false;
  }
};

/**
 * Export analysis as JSON
 */
export const exportAsJSON = (analysis) => {
  const dataStr = JSON.stringify(analysis, null, 2);
  const dataBlob = new Blob([dataStr], { type: 'application/json' });
  const url = URL.createObjectURL(dataBlob);

  const link = document.createElement('a');
  link.href = url;
  link.download = `adelheid-analysis-${Date.now()}.json`;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
};

/**
 * Export analysis as Text
 */
export const exportAsText = (analysis) => {
  let text = `ADELHEID - Analyse de Discours Politique\n`;
  text += `${'='.repeat(50)}\n\n`;
  text += `Date: ${new Date().toLocaleString()}\n`;
  text += `Score: ${analysis.overall_score}/100\n`;
  text += `Modèle: ${analysis.provider?.model || analysis.provider?.provider || 'N/A'}\n\n`;

  text += `RÉSUMÉ\n`;
  text += `${'-'.repeat(50)}\n`;
  text += `${analysis.summary}\n\n`;

  text += `TEXTE ANALYSÉ\n`;
  text += `${'-'.repeat(50)}\n`;
  text += `${analysis.text}\n\n`;

  if (analysis.fallacies && analysis.fallacies.length > 0) {
    text += `SOPHISMES DÉTECTÉS (${analysis.fallacies.length})\n`;
    text += `${'-'.repeat(50)}\n`;
    analysis.fallacies.forEach((fallacy, index) => {
      text += `\n${index + 1}. ${fallacy.type} [${fallacy.severity}]\n`;
      text += `   Description: ${fallacy.description}\n`;
      text += `   Citation: "${fallacy.excerpt}"\n`;
      text += `   Explication: ${fallacy.explanation}\n`;
    });
    text += `\n`;
  }

  if (analysis.cognitive_biases && analysis.cognitive_biases.length > 0) {
    text += `BIAIS COGNITIFS (${analysis.cognitive_biases.length})\n`;
    text += `${'-'.repeat(50)}\n`;
    analysis.cognitive_biases.forEach((bias, index) => {
      text += `\n${index + 1}. ${bias.type}\n`;
      text += `   Description: ${bias.description}\n`;
      text += `   Citation: "${bias.excerpt}"\n`;
      text += `   Explication: ${bias.explanation}\n`;
    });
    text += `\n`;
  }

  if (analysis.persuasive_strategies && analysis.persuasive_strategies.length > 0) {
    text += `STRATÉGIES DE PERSUASION (${analysis.persuasive_strategies.length})\n`;
    text += `${'-'.repeat(50)}\n`;
    analysis.persuasive_strategies.forEach((strategy, index) => {
      text += `\n${index + 1}. ${strategy.type}\n`;
      text += `   Description: ${strategy.description}\n`;
      text += `   Citation: "${strategy.excerpt}"\n`;
      text += `   Explication: ${strategy.explanation}\n`;
    });
    text += `\n`;
  }

  if (analysis.recommendations && analysis.recommendations.length > 0) {
    text += `RECOMMANDATIONS\n`;
    text += `${'-'.repeat(50)}\n`;
    analysis.recommendations.forEach((rec, index) => {
      text += `${index + 1}. ${rec}\n`;
    });
  }

  text += `\n${'='.repeat(50)}\n`;
  text += `Généré par Adelheid - https://adelheid.newsforge.app\n`;

  const dataBlob = new Blob([text], { type: 'text/plain;charset=utf-8' });
  const url = URL.createObjectURL(dataBlob);

  const link = document.createElement('a');
  link.href = url;
  link.download = `adelheid-analysis-${Date.now()}.txt`;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
};
