// import React, { useState } from 'react';
// import './App.css';

// function App() {
//   const [userProfile, setUserProfile] = useState({
//     age: 30,
//     income_lakhs: 15,
//     monthly_spend: 35000,
//     credit_score: 750,
//     preferred_category: 'travel',
//     employment_type: 'salaried'
//   });
  
//   const [recommendations, setRecommendations] = useState(null);
//   const [loading, setLoading] = useState(false);
//   const [error, setError] = useState(null);

//   const handleInputChange = (field, value) => {
//     setUserProfile(prev => ({
//       ...prev,
//       [field]: field.includes('lakhs') || field.includes('spend') || field.includes('score') || field === 'age' 
//         ? Number(value) 
//         : value
//     }));
//   };

//   const handleSubmit = async (e) => {
//     e.preventDefault();
//     setLoading(true);
//     setError(null);
    
//     try {
//       const response = await fetch('http://localhost:8000/api/v1/recommend', {
//         method: 'POST',
//         headers: {
//           'Content-Type': 'application/json',
//         },
//         body: JSON.stringify(userProfile)
//       });
      
//       if (!response.ok) {
//         throw new Error('Failed to get recommendations');
//       }
      
//       const data = await response.json();
//       setRecommendations(data);
//     } catch (err) {
//       console.error('Error:', err);
//       setError('Failed to get recommendations. Make sure the backend is running.');
//     } finally {
//       setLoading(false);
//     }
//   };

//   return (
//     <div className="App">
//       <header className="App-header">
//         <h1>💳 Credit Card Intelligence Platform</h1>
//         <p>Get AI-powered credit card recommendations based on your profile</p>
//       </header>
      
//       <div className="container">
//         <div className="form-container">
//           <h2>Enter Your Details</h2>
//           <form onSubmit={handleSubmit} className="form">
//             <div className="form-row">
//               <div className="form-group">
//                 <label>Age:</label>
//                 <input 
//                   type="number" 
//                   value={userProfile.age}
//                   onChange={(e) => handleInputChange('age', e.target.value)}
//                   min="18"
//                   max="100"
//                   required
//                 />
//               </div>
              
//               <div className="form-group">
//                 <label>Annual Income (Lakhs):</label>
//                 <input 
//                   type="number" 
//                   value={userProfile.income_lakhs}
//                   onChange={(e) => handleInputChange('income_lakhs', e.target.value)}
//                   min="1"
//                   step="0.5"
//                   required
//                 />
//               </div>
//             </div>
            
//             <div className="form-row">
//               <div className="form-group">
//                 <label>Monthly Spending (₹):</label>
//                 <input 
//                   type="number" 
//                   value={userProfile.monthly_spend}
//                   onChange={(e) => handleInputChange('monthly_spend', e.target.value)}
//                   min="1000"
//                   step="1000"
//                   required
//                 />
//               </div>
              
//               <div className="form-group">
//                 <label>Credit Score:</label>
//                 <input 
//                   type="number" 
//                   value={userProfile.credit_score}
//                   onChange={(e) => handleInputChange('credit_score', e.target.value)}
//                   min="300"
//                   max="900"
//                   required
//                 />
//               </div>
//             </div>
            
//             <div className="form-row">
//               <div className="form-group">
//                 <label>Preferred Category:</label>
//                 <select 
//                   value={userProfile.preferred_category}
//                   onChange={(e) => handleInputChange('preferred_category', e.target.value)}
//                 >
//                   <option value="cashback">Cashback</option>
//                   <option value="travel">Travel</option>
//                   <option value="lifestyle">Lifestyle</option>
//                   <option value="fuel">Fuel</option>
//                   <option value="shopping">Shopping</option>
//                 </select>
//               </div>
              
//               <div className="form-group">
//                 <label>Employment Type:</label>
//                 <select 
//                   value={userProfile.employment_type}
//                   onChange={(e) => handleInputChange('employment_type', e.target.value)}
//                 >
//                   <option value="salaried">Salaried</option>
//                   <option value="business">Business</option>
//                   <option value="self-employed">Self Employed</option>
//                   <option value="student">Student</option>
//                   <option value="retired">Retired</option>
//                 </select>
//               </div>
//             </div>
            
//             <button type="submit" className="submit-btn" disabled={loading}>
//               {loading ? 'Analyzing...' : 'Get Recommendations'}
//             </button>
//           </form>
          
//           {error && (
//             <div className="error-message">
//               {error}
//             </div>
//           )}
//         </div>
        
//         {recommendations && (
//           <div className="recommendations">
//             <h2>Your Personalized Recommendations</h2>
//             <div className="user-segment">
//               Profile Segment: <span>{recommendations.user_segment}</span>
//             </div>
            
//             <div className="cards-container">
//               {recommendations.recommendations?.map((card, index) => (
//                 <div key={index} className="card-recommendation">
//                   <div className="card-header">
//                     <h3>{card.card_name}</h3>
//                     <span className="match-score">{card.suitability_score}% Match</span>
//                   </div>
                  
//                   <div className="card-details">
//                     <div className="detail-item">
//                       <span className="label">Annual Fee:</span>
//                       <span className="value">₹{card.annual_fee.toLocaleString()}</span>
//                     </div>
//                     <div className="detail-item">
//                       <span className="label">Est. Annual Rewards:</span>
//                       <span className="value highlight">₹{Math.round(card.estimated_rewards).toLocaleString()}</span>
//                     </div>
//                     <div className="detail-item">
//                       <span className="label">Confidence:</span>
//                       <span className="value">{(card.confidence_score * 100).toFixed(0)}%</span>
//                     </div>
//                   </div>
                  
//                   <div className="reasons">
//                     <h4>Why this card?</h4>
//                     <ul>
//                       {card.recommendation_reasons?.map((reason, idx) => (
//                         <li key={idx}>{reason}</li>
//                       ))}
//                     </ul>
//                   </div>
//                 </div>
//               ))}
//             </div>
//           </div>
//         )}
//       </div>
//     </div>
//   );
// }

// export default App;

//========================================


import React, { useState, useEffect } from 'react';
import './App.css';
import Header from './components/Header';
import RecommendationForm from './components/RecommendationForm';
import ResultCard from './components/ResultCard';
import Dashboard from './components/Dashboard';
import api from './services/api';

function App() {
  const [activeTab, setActiveTab] = useState('recommendations');
  const [recommendations, setRecommendations] = useState(null);
  const [segments, setSegments] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Load segments on mount
    loadSegments();
  }, []);

  const loadSegments = async () => {
    try {
      const data = await api.getSegments();
      setSegments(data);
    } catch (err) {
      console.error('Failed to load segments:', err);
    }
  };

  const handleRecommendationSubmit = async (userProfile) => {
    setLoading(true);
    setError(null);
    
    try {
      const data = await api.getRecommendations(userProfile);
      setRecommendations(data);
    } catch (err) {
      setError('Failed to get recommendations. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <Header />
      
      <div className="nav-tabs">
        <button 
          className={`tab ${activeTab === 'recommendations' ? 'active' : ''}`}
          onClick={() => setActiveTab('recommendations')}
        >
          Get Recommendations
        </button>
        <button 
          className={`tab ${activeTab === 'dashboard' ? 'active' : ''}`}
          onClick={() => setActiveTab('dashboard')}
        >
          Market Dashboard
        </button>
      </div>

      <div className="container">
        {error && (
          <div className="error-banner">
            {error}
            <button onClick={() => setError(null)}>×</button>
          </div>
        )}

        {activeTab === 'recommendations' && (
          <div className="recommendation-section">
            <RecommendationForm 
              onSubmit={handleRecommendationSubmit}
              loading={loading}
            />
            
            {recommendations && (
              <div className="results-section">
                <h2>Your Personalized Recommendations</h2>
                <div className="user-segment">
                  <span>Profile Segment:</span>
                  <strong>{recommendations.user_segment}</strong>
                </div>
                
                <div className="cards-grid">
                  {recommendations.recommendations.map((card, index) => (
                    <ResultCard key={index} card={card} index={index} />
                  ))}
                </div>

                {recommendations.anti_recommendations?.length > 0 && (
                  <div className="anti-recommendations">
                    <h3>⚠️ Cards to Avoid</h3>
                    {recommendations.anti_recommendations.map((card, index) => (
                      <div key={index} className="avoid-card">
                        <h4>{card.card_name}</h4>
                        <span className="risk-score">Risk: {(card.risk_score * 100).toFixed(0)}%</span>
                        <ul>
                          {card.avoidance_reasons.map((reason, idx) => (
                            <li key={idx}>{reason}</li>
                          ))}
                        </ul>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {activeTab === 'dashboard' && (
          <Dashboard segments={segments} />
        )}
      </div>
    </div>
  );
}

export default App;