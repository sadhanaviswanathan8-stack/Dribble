from django.shortcuts import render


def home(request):
    designs = [
        {
            "title": "Creative Branding",
            "designer": "Alex Morgan",
            "likes": 245,
            "image": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=900",
        },
        {
            "title": "Modern Workspace",
            "designer": "Sarah Design",
            "likes": 189,
            "image": "https://images.unsplash.com/photo-1497366216548-37526070297c?w=900",
        },
        {
            "title": "Website Design",
            "designer": "John Creative",
            "likes": 320,
            "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=900",
        },
        {
            "title": "Interior Inspiration",
            "designer": "Emma Studio",
            "likes": 156,
            "image": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=900",
        },
        {
            "title": "Creative Design",
            "designer": "David Arts",
            "likes": 278,
            "image": "https://images.unsplash.com/photo-1494438639946-1ebd1d20bf85?w=900",
        },
        {
            "title": "Brand Identity",
            "designer": "Olivia Design",
            "likes": 198,
            "image": "https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?w=900",
        },
    ]
    return render(request, "gallery/home.html", {"designs": designs})
