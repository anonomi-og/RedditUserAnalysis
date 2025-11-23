import React, { useState } from 'react';

const SearchBar = ({ onSearch, loading }) => {
    const [username, setUsername] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (username.trim()) {
            onSearch(username.trim());
        }
    };

    return (
        <form onSubmit={handleSubmit} className="search-bar">
            <input
                type="text"
                placeholder="Enter Reddit Username..."
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                disabled={loading}
            />
            <button type="submit" disabled={loading}>
                {loading ? 'Analyzing...' : 'Analyze'}
            </button>
        </form>
    );
};

export default SearchBar;
