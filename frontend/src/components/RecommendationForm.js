import React, { useState } from 'react';

function RecommendationForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    age: 30,
    income_lakhs: 15,
    monthly_spend: 35000,
    credit_score: 750,
    existing_cards: 2,
    employment_type: 'salaried',
    preferred_category: 'travel'
  });

  const handleChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: field === 'employment_type' || field === 'preferred_category' 
        ? value 
        : Number(value)
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <div className="form-card">
      <h2>Enter Your Details</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-grid">
          <div className="form-group">
            <label>Age</label>
            <input
              type="number"
              value={formData.age}
              onChange={(e) => handleChange('age', e.target.value)}
              min="18"
              max="100"
              required
            />
          </div>

          <div className="form-group">
            <label>Annual Income (Lakhs)</label>
            <input
              type="number"
              value={formData.income_lakhs}
              onChange={(e) => handleChange('income_lakhs', e.target.value)}
              min="0"
              step="0.5"
              required
            />
          </div>

          <div className="form-group">
            <label>Monthly Spending (₹)</label>
            <input
              type="number"
              value={formData.monthly_spend}
              onChange={(e) => handleChange('monthly_spend', e.target.value)}
              min="1000"
              step="1000"
              required
            />
          </div>

          <div className="form-group">
            <label>Credit Score</label>
            <input
              type="number"
              value={formData.credit_score}
              onChange={(e) => handleChange('credit_score', e.target.value)}
              min="300"
              max="900"
              required
            />
          </div>

          <div className="form-group">
            <label>Existing Cards</label>
            <input
              type="number"
              value={formData.existing_cards}
              onChange={(e) => handleChange('existing_cards', e.target.value)}
              min="0"
              max="20"
            />
          </div>

          <div className="form-group">
            <label>Employment Type</label>
            <select
              value={formData.employment_type}
              onChange={(e) => handleChange('employment_type', e.target.value)}
            >
              <option value="salaried">Salaried</option>
              <option value="business">Business</option>
              <option value="self_employed">Self Employed</option>
              <option value="student">Student</option>
              <option value="retired">Retired</option>
            </select>
          </div>

          <div className="form-group">
            <label>Preferred Category</label>
            <select
              value={formData.preferred_category}
              onChange={(e) => handleChange('preferred_category', e.target.value)}
            >
              <option value="travel">Travel</option>
              <option value="cashback">Cashback</option>
              <option value="lifestyle">Lifestyle</option>
              <option value="shopping">Shopping</option>
              <option value="dining">Dining</option>
              <option value="fuel">Fuel</option>
              <option value="general">General</option>
            </select>
          </div>
        </div>

        <button type="submit" className="submit-btn" disabled={loading}>
          {loading ? 'Analyzing...' : 'Get Recommendations'}
        </button>
      </form>
    </div>
  );
}

export default RecommendationForm;