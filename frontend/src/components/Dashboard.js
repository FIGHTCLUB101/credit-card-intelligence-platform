import React, { useEffect, useState } from 'react';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import api from '../services/api';

function Dashboard({ segments }) {
  const [marketInsights, setMarketInsights] = useState(null);

  useEffect(() => {
    loadMarketInsights();
  }, []);

  const loadMarketInsights = async () => {
    try {
      const data = await api.getMarketInsights();
      setMarketInsights(data);
    } catch (err) {
      console.error('Failed to load market insights:', err);
    }
  };

  const COLORS = ['#8884d8', '#82ca9d', '#ffc658', '#ff7c7c', '#8dd1e1'];

  if (!segments && !marketInsights) {
    return <div className="loading">Loading dashboard data...</div>;
  }

  return (
    <div className="dashboard">
      <h2>Market Intelligence Dashboard</h2>

      {segments && (
        <div className="dashboard-section">
          <h3>Customer Segments Distribution</h3>
          <div className="chart-grid">
            <div className="chart-container">
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie
                    data={segments.segments}
                    cx="50%"
                    cy="50%"
                    labelLine={false}
                    label={({ name, percentage }) => `${name}: ${percentage.toFixed(1)}%`}
                    outerRadius={80}
                    fill="#8884d8"
                    dataKey="size"
                  >
                    {segments.segments.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>

            <div className="chart-container">
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={segments.segments}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="avg_income" fill="#8884d8" name="Avg Income (L)" />
                  <Bar dataKey="avg_cards" fill="#82ca9d" name="Avg Cards" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="segment-details">
            <h4>Segment Characteristics</h4>
            <div className="segment-grid">
              {segments.segments.map((segment, index) => (
                <div key={index} className="segment-card">
                  <h5>{segment.name}</h5>
                  <p className="segment-size">{segment.size} customers ({segment.percentage}%)</p>
                  <ul>
                    {segment.characteristics.map((char, idx) => (
                      <li key={idx}>{char}</li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {marketInsights && (
        <div className="dashboard-section">
          <h3>Market Insights</h3>
          <div className="insights-grid">
            <div className="insight-card">
              <h4>Total Cards in Market</h4>
              <p className="big-number">{marketInsights.total_cards}</p>
            </div>
            <div className="insight-card">
              <h4>Digital Adoption</h4>
              <p className="big-number">{marketInsights.trends.digital_adoption}%</p>
            </div>
            <div className="insight-card">
              <h4>Contactless Usage</h4>
              <p className="big-number">{marketInsights.trends.contactless_usage}%</p>
            </div>
            <div className="insight-card">
              <h4>UPI Integration</h4>
              <p className="big-number">{marketInsights.trends.upi_integration}%</p>
            </div>
          </div>

          <div className="market-segments">
            <h4>Market Segments by Size</h4>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={marketInsights.market_segments}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="size" fill="#8884d8" name="Market Size (Cr)" />
                <Bar dataKey="growth" fill="#82ca9d" name="Growth %" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}
    </div>
  );
}

export default Dashboard;