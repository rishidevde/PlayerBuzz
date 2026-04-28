const BASE_URL = "http://localhost:8081/api";

async function request(path, params = {}) {
  const url = new URL(`${BASE_URL}${path}`);
  Object.keys(params).forEach(key => {
    if (params[key] != null) url.searchParams.append(key, params[key]);
  });
  
  const res = await fetch(url);
  if (!res.ok) throw new Error(`API Error: ${res.status}`);
  return res.json();
}

export const api = {
  async getAthletes({ sport = "All Sports", search = "" } = {}) {
    const params = {};
    if (sport && sport !== "All Sports") params.sport = sport;
    if (search) params.q = search;
    
    // Use search endpoint if search query is provided, otherwise use players endpoint
    if (search) {
      const data = await request("/search", { q: search });
      // Map results back to expected athlete structure
      return data.results.map(p => ({
        id: p.id,
        name: p.name,
        initials: p.initials,
        avatarColor: p.avatar_color,
        sport: p.sport,
        team: p.team,
        role: p.role,
        bio: p.bio,
        image: p.image_url,
        stats: JSON.parse(p.stats_json || "{}"),
        statLabels: JSON.parse(p.stat_labels || "[]"),
        trending: false
      }));
    } else {
      return request("/players", params);
    }
  },

  async getAthleteById(id) {
    return request(`/players/${id}`);
  },

  async getFeed({ athleteIds = [] } = {}) {
    const params = {};
    if (athleteIds.length > 0) params.athleteIds = athleteIds.join(",");
    return request("/feed", params);
  },

  async getFeedForAthlete(athleteId) {
    return request(`/players/${athleteId}/articles`);
  },

  async getTrending() {
    // trendingNews and liveMatches are still mock for now in api.py leaderboard
    // but we can at least get real trending athletes
    const data = await request("/buzz/leaderboard", { limit: 3 });
    return { 
      athletes: data.leaderboard.map(p => ({
        id: p.player_id,
        name: p.name,
        sport: p.sport,
        initials: p.initials,
        avatarColor: p.avatar_color
      })),
      news: [
        { id: 1, tag: "Football · Trending", title: "Champions League Final Preview", posts: "12.5k posts" },
        { id: 2, tag: "Cricket · Trending",  title: "IPL 2025 Auction Updates", posts: "8.2k posts" },
      ],
      liveMatches: [
        { id: 1, league: "Premier League", home: "Man United", away: "Liverpool", homeScore: 2, awayScore: 1, time: "67' · 2nd Half" },
      ]
    };
  },

  async getNotifications() {
    // For now returning empty notifications or mock
    return [
      { id: 1, message: "Welcome to AthleteX!", time: "Just now", read: false }
    ];
  },

  async search(query) {
    const data = await request("/search", { q: query });
    // This is used by the global search. Map results.
    const athletes = data.results.map(p => ({
      id: p.id,
      name: p.name,
      sport: p.sport,
      initials: p.initials,
      avatarColor: p.avatar_color,
      team: p.team
    }));
    
    // For matchedPosts, we don't have a global search for articles yet in api.py
    // so we'll return an empty list or something similar
    return { athletes, posts: [] };
  },
};
