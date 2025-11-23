import React from 'react';
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, AreaChart, Area, XAxis, YAxis, CartesianGrid, Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Treemap } from 'recharts';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';
import './Dashboard.css';

// Fix Leaflet marker icon issue
import icon from 'leaflet/dist/images/marker-icon.png';
import iconShadow from 'leaflet/dist/images/marker-shadow.png';

let DefaultIcon = L.icon({
    iconUrl: icon,
    shadowUrl: iconShadow,
    iconSize: [25, 41],
    iconAnchor: [12, 41]
});

L.Marker.prototype.options.icon = DefaultIcon;

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884d8', '#82ca9d'];

const Dashboard = ({ data }) => {
    if (!data) return null;

    const {
        username,
        sentiment_analysis,
        subreddit_stats,
        subreddit_categories,
        activity_timeline,
        personality_profile,
        word_cloud,
        interaction_scores,
        estimated_age,
        political_bias,
        activity_heatmap,
        estimated_location,
        notable_quotes,
        content_highlights,
        user_info
    } = data;

    // Prepare data for charts
    const subredditData = Object.entries(subreddit_stats || {}).map(([name, value]) => ({ name, value }));

    // Personality Data
    const personalityData = personality_profile ? Object.entries(personality_profile).map(([subject, A]) => ({ subject, A, fullMark: 10 })) : [];

    // Heatmap Helper
    const getHeatmapColor = (value) => {
        if (value === 0) return '#eee';
        // Simple scale: max assumed around 10-20 for a single hour slot for normal users, but could be higher.
        // We'll cap opacity at 1 for values > 10
        const opacity = Math.min(value / 5, 1);
        return `rgba(0, 128, 0, ${opacity})`; // Green scale
    };

    const days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
    const hours = Array.from({ length: 24 }, (_, i) => i);

    return (
        <div className="dashboard">
            <header className="dashboard-header">
                <h2>Analysis for u/{username}</h2>
                <div className="badges">
                    <span className="badge age">Est. Age: {estimated_age}</span>
                    <span className="badge bias">Bias: {political_bias}</span>
                    <span className="badge sentiment">Sentiment: {sentiment_analysis?.overall}</span>
                </div>
            </header>

            <div className="grid-container">
                {/* User Info */}
                {user_info && (
                    <div className="card user-info">
                        <h3>User Stats</h3>
                        <div className="user-info-grid">
                            <div className="info-item">
                                <span className="info-label">Link Karma</span>
                                <span className="info-value">{user_info.link_karma?.toLocaleString()}</span>
                            </div>
                            <div className="info-item">
                                <span className="info-label">Comment Karma</span>
                                <span className="info-value">{user_info.comment_karma?.toLocaleString()}</span>
                            </div>
                            <div className="info-item">
                                <span className="info-label">Total Posts</span>
                                <span className="info-value">{user_info.total_posts}</span>
                            </div>
                            <div className="info-item">
                                <span className="info-label">Total Comments</span>
                                <span className="info-value">{user_info.total_comments}</span>
                            </div>
                            <div className="info-item">
                                <span className="info-label">Account Created</span>
                                <span className="info-value">{new Date(user_info.account_created * 1000).toLocaleDateString()}</span>
                            </div>
                        </div>
                    </div>
                )}

                {/* Subreddit Distribution */}
                <div className="card subreddits">
                    <h3>Top Subreddits</h3>
                    <ResponsiveContainer width="100%" height={300}>
                        <PieChart>
                            <Pie
                                data={subredditData}
                                cx="50%"
                                cy="50%"
                                outerRadius={80}
                                fill="#8884d8"
                                dataKey="value"
                                label={({ name }) => name}
                            >
                                {subredditData.map((entry, index) => (
                                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                ))}
                            </Pie>
                            <Tooltip />
                        </PieChart>
                    </ResponsiveContainer>
                </div>

                {/* Activity Timeline */}
                <div className="card timeline" style={{ gridColumn: '1 / -1' }}>
                    <h3>Activity Timeline</h3>
                    <ResponsiveContainer width="100%" height={300}>
                        <AreaChart data={activity_timeline || []} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
                            <defs>
                                <linearGradient id="colorPosts" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#8884d8" stopOpacity={0.8} />
                                    <stop offset="95%" stopColor="#8884d8" stopOpacity={0} />
                                </linearGradient>
                                <linearGradient id="colorComments" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#82ca9d" stopOpacity={0.8} />
                                    <stop offset="95%" stopColor="#82ca9d" stopOpacity={0} />
                                </linearGradient>
                            </defs>
                            <XAxis dataKey="date" />
                            <YAxis />
                            <CartesianGrid strokeDasharray="3 3" />
                            <Tooltip />
                            <Area type="monotone" dataKey="posts" stroke="#8884d8" fillOpacity={1} fill="url(#colorPosts)" />
                            <Area type="monotone" dataKey="comments" stroke="#82ca9d" fillOpacity={1} fill="url(#colorComments)" />
                        </AreaChart>
                    </ResponsiveContainer>
                </div>

                {/* Personality Radar */}
                {personalityData.length > 0 && (
                    <div className="card personality">
                        <h3>Personality Profile (Big 5)</h3>
                        <ResponsiveContainer width="100%" height={300}>
                            <RadarChart cx="50%" cy="50%" outerRadius="80%" data={personalityData}>
                                <PolarGrid />
                                <PolarAngleAxis dataKey="subject" />
                                <PolarRadiusAxis angle={30} domain={[0, 10]} />
                                <Radar name="User" dataKey="A" stroke="#8884d8" fill="#8884d8" fillOpacity={0.6} />
                                <Tooltip />
                            </RadarChart>
                        </ResponsiveContainer>
                    </div>
                )}

                {/* Toxicity / Wholesomeness */}
                {interaction_scores && (
                    <div className="card interaction">
                        <h3>Interaction Style</h3>
                        <div className="interaction-meter">
                            <div className="meter-label">
                                <span>Wholesomeness</span>
                                <span>{interaction_scores.wholesomeness}%</span>
                            </div>
                            <div className="progress-bar">
                                <div className="progress-fill wholesome" style={{ width: `${interaction_scores.wholesomeness}%`, backgroundColor: '#4caf50' }}></div>
                            </div>
                        </div>
                        <div className="interaction-meter" style={{ marginTop: '1rem' }}>
                            <div className="meter-label">
                                <span>Toxicity</span>
                                <span>{interaction_scores.toxicity}%</span>
                            </div>
                            <div className="progress-bar">
                                <div className="progress-fill toxic" style={{ width: `${interaction_scores.toxicity}%`, backgroundColor: '#f44336' }}></div>
                            </div>
                        </div>
                    </div>
                )}

                {/* Subreddit Treemap */}
                {subreddit_categories && subreddit_categories.length > 0 && (
                    <div className="card treemap" style={{ gridColumn: '1 / -1' }}>
                        <h3>Subreddit Interests</h3>
                        <ResponsiveContainer width="100%" height={300}>
                            <Treemap
                                data={subreddit_categories}
                                dataKey="size"
                                aspectRatio={4 / 3}
                                stroke="#fff"
                                fill="#8884d8"
                            >
                                <Tooltip />
                            </Treemap>
                        </ResponsiveContainer>
                    </div>
                )}

                {/* Word Cloud */}
                {word_cloud && (
                    <div className="card wordcloud" style={{ gridColumn: '1 / -1' }}>
                        <h3>Most Used Words</h3>
                        <div className="wordcloud-container" style={{ display: 'flex', flexWrap: 'wrap', gap: '10px', justifyContent: 'center', padding: '20px' }}>
                            {word_cloud.map((w, i) => {
                                const size = Math.max(12, Math.min(60, w.value * 2)); // Simple scaling
                                return (
                                    <span key={i} style={{ fontSize: `${size}px`, color: COLORS[i % COLORS.length] }}>
                                        {w.text}
                                    </span>
                                );
                            })}
                        </div>
                    </div>
                )}

                {/* Activity Heatmap */}
                <div className="card activity" style={{ gridColumn: '1 / -1' }}>
                    <h3>Activity Heatmap (Day vs Hour)</h3>
                    <div className="heatmap-container">
                        <div className="heatmap-grid">
                            {/* Header Row */}
                            <div></div> {/* Corner */}
                            {hours.map(h => (
                                <div key={h} className="heatmap-header">{h}</div>
                            ))}

                            {/* Rows */}
                            {days.map(day => (
                                <React.Fragment key={day}>
                                    <div className="heatmap-day-label">{day.substring(0, 3)}</div>
                                    {hours.map(hour => {
                                        const cell = activity_heatmap?.find(x => x.day === day && x.hour === hour);
                                        const val = cell ? cell.value : 0;
                                        return (
                                            <div
                                                key={`${day}-${hour}`}
                                                className="heatmap-cell"
                                                style={{ backgroundColor: getHeatmapColor(val) }}
                                                title={`${day} ${hour}:00 - ${val} actions`}
                                            />
                                        );
                                    })}
                                </React.Fragment>
                            ))}
                        </div>
                    </div>
                </div>

                {/* Content Highlights */}
                {content_highlights && (
                    <div className="card highlights" style={{ gridColumn: '1 / -1' }}>
                        <h3>Content Highlights</h3>
                        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '1rem' }}>
                            {content_highlights.top_post && (
                                <div className="highlight-item top">
                                    <div className="highlight-header">
                                        <strong>Top Post</strong>
                                        <span className="highlight-score">Score: {content_highlights.top_post.score}</span>
                                    </div>
                                    <div className="highlight-content">"{content_highlights.top_post.title}"</div>
                                    <a href={content_highlights.top_post.url} target="_blank" rel="noopener noreferrer" className="highlight-link">View Post</a>
                                </div>
                            )}
                            {content_highlights.top_comment && (
                                <div className="highlight-item top">
                                    <div className="highlight-header">
                                        <strong>Top Comment</strong>
                                        <span className="highlight-score">Score: {content_highlights.top_comment.score}</span>
                                    </div>
                                    <div className="highlight-content">"{content_highlights.top_comment.body.substring(0, 100)}..."</div>
                                </div>
                            )}
                            {content_highlights.most_discussed_post && (
                                <div className="highlight-item controversial">
                                    <div className="highlight-header">
                                        <strong>Most Discussed Post</strong>
                                        <span className="highlight-score">{content_highlights.most_discussed_post.num_comments} comments</span>
                                    </div>
                                    <div className="highlight-content">"{content_highlights.most_discussed_post.title}"</div>
                                    <a href={content_highlights.most_discussed_post.url} target="_blank" rel="noopener noreferrer" className="highlight-link">View Post</a>
                                </div>
                            )}
                            {content_highlights.lowest_post && content_highlights.lowest_post.score < 0 && (
                                <div className="highlight-item low">
                                    <div className="highlight-header">
                                        <strong>Lowest Post</strong>
                                        <span className="highlight-score">Score: {content_highlights.lowest_post.score}</span>
                                    </div>
                                    <div className="highlight-content">"{content_highlights.lowest_post.title}"</div>
                                </div>
                            )}
                        </div>
                    </div>
                )}

                {/* Location Map */}
                {estimated_location && estimated_location.lat && (
                    <div className="card map">
                        <h3>Estimated Location: {estimated_location.name}</h3>
                        <MapContainer center={[estimated_location.lat, estimated_location.lng]} zoom={5} style={{ height: '300px', width: '100%' }}>
                            <TileLayer
                                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                            />
                            <Marker position={[estimated_location.lat, estimated_location.lng]}>
                                <Popup>
                                    {username} is likely here.
                                </Popup>
                            </Marker>
                        </MapContainer>
                    </div>
                )}

                {/* Notable Quotes */}
                <div className="card quotes">
                    <h3>Notable Quotes</h3>
                    <ul>
                        {(notable_quotes || []).map((quote, idx) => (
                            <li key={idx}>"{quote}"</li>
                        ))}
                    </ul>
                </div>

                {/* Sentiment Details */}
                <div className="card sentiment-details">
                    <h3>Sentiment Analysis</h3>
                    <p>{sentiment_analysis?.details}</p>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
