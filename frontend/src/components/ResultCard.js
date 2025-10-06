import React, { useState } from 'react';

function ResultCard({ card, index }) {
  const [expanded, setExpanded] = useState(false);

  return (
    <div className={`result-card ${index === 0 ? 'best-match' : ''}`}>
      {index === 0 && <div className="best-badge">Best Match</div>}
      
      <div className="card-header">
        <h3>{card.card_name}</h3>
        <span className="match-score">{card.suitability_score}%</span>
      </div>

      <div className="card-issuer">{card.issuer} • {card.card_type}</div>

      <div className="card-metrics">
        <div className="metric">
          <span className="label">Annual Fee</span>
          <span className="value">₹{card.annual_fee.toLocaleString()}</span>
        </div>
        <div className="metric">
          <span className="label">Reward Rate</span>
          <span className="value">{card.reward_rate}%</span>
        </div>
        <div className="metric">
          <span className="label">Est. Rewards</span>
          <span className="value highlight">₹{Math.round(card.estimated_rewards).toLocaleString()}</span>
        </div>
      </div>

      <div className="reasons">
        <h4>Why this card?</h4>
        <ul>
          {card.recommendation_reasons.slice(0, expanded ? undefined : 2).map((reason, idx) => (
            <li key={idx}>{reason}</li>
          ))}
        </ul>
        {card.recommendation_reasons.length > 2 && (
          <button 
            className="expand-btn"
            onClick={() => setExpanded(!expanded)}
          >
            {expanded ? 'Show Less' : 'Show More'}
          </button>
        )}
      </div>

      {card.key_benefits && card.key_benefits.length > 0 && (
        <div className="benefits">
          <h4>Key Benefits</h4>
          <div className="benefit-tags">
            {card.key_benefits.slice(0, 3).map((benefit, idx) => (
              <span key={idx} className="benefit-tag">{benefit}</span>
            ))}
          </div>
        </div>
      )}

      <div className="confidence-bar">
        <span className="confidence-label">Confidence: {(card.confidence_score * 100).toFixed(0)}%</span>
        <div className="bar">
          <div 
            className="fill" 
            style={{ width: `${card.confidence_score * 100}%` }}
          ></div>
        </div>
      </div>
    </div>
  );
}

export default ResultCard;