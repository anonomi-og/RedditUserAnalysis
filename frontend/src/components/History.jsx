import React from 'react';

const History = ({ history, onSelect }) => {
    if (!history || history.length === 0) return null;

    return (
        <div className="history-section">
            <h3>Recent Analyses</h3>
            <div className="history-list">
                {history.map((item) => (
                    <div key={item.id} className="history-item" onClick={() => onSelect(item.username)}>
                        <span className="history-username">u/{item.username}</span>
                        <span className="history-date">{new Date(item.updated_at || item.created_at).toLocaleDateString()}</span>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default History;
