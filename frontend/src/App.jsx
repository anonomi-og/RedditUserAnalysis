import React, { useState, useEffect } from 'react';
import SearchBar from './components/SearchBar';
import Dashboard from './components/Dashboard';
import History from './components/History';
import { analyzeUser, getHistory } from './api';
import './index.css';

function App() {
  const [data, setData] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchHistory = async () => {
    try {
      const res = await getHistory();
      setHistory(res.data);
    } catch (err) {
      console.error("Failed to fetch history", err);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  const handleSearch = async (username) => {
    setLoading(true);
    setError(null);
    setData(null);
    try {
      const res = await analyzeUser(username);
      setData(res.data);
      fetchHistory(); // Refresh history
    } catch (err) {
      setError("Failed to analyze user. Please check the username or try again later.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="main-header">
        <h1>Reddit User Analysis</h1>
      </header>

      <main>
        <div className="sidebar">
          <SearchBar onSearch={handleSearch} loading={loading} />
          <History history={history} onSelect={handleSearch} />
        </div>

        <div className="content">
          {loading && <div className="loading">Analyzing user data... this may take a moment.</div>}
          {error && <div className="error">{error}</div>}
          {!loading && !data && !error && (
            <div className="placeholder">
              <p>Enter a Reddit username to generate a profile.</p>
            </div>
          )}
          {data && <Dashboard data={data} />}
        </div>
      </main>
    </div>
  );
}

export default App;
