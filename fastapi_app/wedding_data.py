"""
Wedding & Sagan event details, itinerary, invitations and metadata.
"""

WEDDING_DETAILS = {
    "title": "Sagan & Wedding Celebrations",
    "hashtag": "#Shaigothershai",
    "couple": {
        "groom": "Shaiwal Sachdev",
        "groom_parents": "Mrs. Seema & Kamal Sachdev",
        "groom_grandparents": "Late Om Prakash Sachdev & Late Shakuntala Devi",
        "bride": "Shaila Manaktahla",
        "bride_parents": "Mrs. Mukta & Gurmeet Singh"
    },
    "cute_quote": "Mere Chachu ki Shaadi me Jaroor Aaana! — Naisha (D/o Shantanu & Natasha Sachdev)",
    "events": [
        {
            "id": "sagan",
            "name": "Sagan & Ring Ceremony",
            "tagline": "When rings sparkle and promises are sealed",
            "icon": "💍",
            "badge": "Grand Evening",
            "date_display": "Saturday, December 5, 2026",
            "time_display": "7:30 PM Onwards",
            "iso_date": "2026-12-05T19:30:00",
            "venue_name": "Mint Hall, The Sheridan by Kawatra's",
            "venue_city": "Faridabad, Haryana",
            "metro": "Violet Line · Sant Surdas (Sihi) Metro Station, Faridabad",
            "google_maps_query": "The Sheridan by Kawatra, Faridabad",
            "dress_code": "Indo-Western / Formal Glam",
            "theme_color": "from-amber-500/20 to-rose-500/10",
            "border_accent": "border-amber-400/40"
        },
        {
            "id": "haldi",
            "name": "Haldi Ceremony",
            "tagline": "Golden glows, playful laughter, and turmeric blessings",
            "icon": "✨",
            "badge": "Morning Celebration",
            "date_display": "Sunday, December 6, 2026",
            "time_display": "11:00 AM Onwards",
            "iso_date": "2026-12-06T11:00:00",
            "venue_name": "Ground Floor, Opera Hall, Meriton Hotel",
            "venue_city": "Nehru Place, New Delhi",
            "metro": "Magenta Line · Near Okhla NSIC Metro Station",
            "google_maps_query": "Meriton Hotel Nehru Place New Delhi",
            "dress_code": "Shades of Yellow & Sunshine Bright",
            "theme_color": "from-yellow-500/20 to-amber-500/10",
            "border_accent": "border-yellow-400/40"
        },
        {
            "id": "wedding",
            "name": "The Wedding & Pheras",
            "tagline": "Two souls, seven vows, an eternity of togetherness",
            "icon": "👰🤵",
            "badge": "The Big Night",
            "date_display": "Sunday, December 6, 2026",
            "time_display": "8:00 PM Onwards",
            "iso_date": "2026-12-06T20:00:00",
            "venue_name": "Rosella by SK",
            "venue_city": "Faridabad, Haryana",
            "metro": "Violet Line · Sector 28 Faridabad Metro Station (Approx 500m)",
            "google_maps_query": "Rosella by SK Faridabad",
            "dress_code": "Traditional Royal & Ethnic Splendor",
            "theme_color": "from-rose-600/25 to-pink-600/15",
            "border_accent": "border-rose-400/50"
        },
        {
            "id": "blessing",
            "name": "Post-Wedding Satsang & Dinner",
            "tagline": "Seeking divine grace & Guru's holy blessings",
            "icon": "🪔",
            "badge": "Divine Blessings",
            "date_display": "Thursday, December 10, 2026",
            "time_display": "Kirtan 4:30 PM · Dinner 7:00 PM",
            "iso_date": "2026-12-10T16:30:00",
            "venue_name": "Shri Anandpur Satsang Bhawan",
            "venue_city": "Hind Nagar, LDA Colony, Lucknow",
            "metro": "Opp. Kailash Palace, Near Komal Ice Cream, Lucknow",
            "google_maps_query": "Shri Anandpur Satsang Aashram Hind Nagar Lucknow",
            "dress_code": "Traditional Sober & Elegant",
            "theme_color": "from-orange-500/20 to-amber-500/10",
            "border_accent": "border-orange-400/40"
        }
    ],
    "videos": [
        {
            "id": "save-the-date-reel",
            "title": "Save The Date Reel (6 Dec 2026)",
            "sub": "Childhood Memories Save The Date Video • Shaiwal & Shaila",
            "duration": "0:43",
            "badge": "Save The Date 💕",
            "video_url": "/static/videos/save_the_date_reel.mp4",
            "poster_url": "/static/videos/save_the_date_reel_poster.jpg",
            "features": ["Childhood Memories", "5 Days Countdown", "S&S Monogram"]
        },
        {
            "id": "wedding-invite-bride",
            "title": "Bride's Family Wedding Invite",
            "sub": "Official Video Invitation from Shaila (Bride's Family)",
            "duration": "0:50",
            "badge": "Bride's Family Special 👰",
            "video_url": "/static/videos/wedding_invite_bride.mp4",
            "poster_url": "/static/videos/wedding_invite_bride_poster.jpg",
            "features": ["Shaila & Shaiwal Love Story", "Sagan & Wedding Details", "Bride's Family Blessings"]
        },
        {
            "id": "wedding-invite-bride-haldi",
            "title": "Bride's Family Wedding Invite (+ Haldi)",
            "sub": "Complete Invitation from Bride's Family including Haldi Ceremony & Wedding Details",
            "duration": "1:04",
            "badge": "Bride's Family (Extended) 👰",
            "video_url": "/static/videos/wedding_invite_bride_haldi.mp4",
            "poster_url": "/static/videos/wedding_invite_bride_haldi_poster.jpg",
            "features": ["Includes Haldi Ceremony", "Sagan & Wedding Details", "Extended Soundtrack"]
        },
        {
            "id": "wedding-invite-haldi",
            "title": "Groom's Family Wedding Invite + Haldi Version",
            "sub": "Complete Invitation from Groom's Family including Haldi Ceremony, Sagan & Wedding Details",
            "duration": "1:24",
            "badge": "Groom's Family (Extended) 🤵",
            "video_url": "/static/videos/wedding_invite_haldi.mp4",
            "poster_url": "/static/videos/wedding_invite_haldi_poster.jpg",
            "features": ["Includes Haldi Ceremony at Meriton", "Groom's Family Greetings", "Full Extended Soundtrack"]
        },
        {
            "id": "wedding-invite",
            "title": "Groom's Family Wedding Invite",
            "sub": "Official Sagan & Wedding Video Invitation from Groom's Family",
            "duration": "0:42",
            "badge": "Groom's Family (Main) 🤵",
            "video_url": "/static/videos/wedding_invite.mp4",
            "poster_url": "/static/videos/wedding_invite_poster.jpg",
            "features": ["Sagan & Ring Ceremony", "Varmala & Wedding Evening", "Groom's Family Edition"]
        }
    ],
    "rsvp_contacts": [
        {"name": "Shantanu Sachdev", "phone": "+91 96209 50002", "tel": "9620950002"},
        {"name": "Kamal Sachdev", "phone": "+91 80524 18822", "tel": "8052418822"},
        {"name": "Seema Sachdev", "phone": "+91 81279 56641", "tel": "8127956641"}
    ]
}
