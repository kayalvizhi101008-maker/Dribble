from django.shortcuts import render

def home(request):
    shots = [
        {"img": "https://picsum.photos/seed/d1/400/300", "designer": "Aarav Sharma",  "likes": 1200},
        {"img": "https://picsum.photos/seed/d2/400/300", "designer": "Meera Iyer",    "likes": 980},
        {"img": "https://picsum.photos/seed/d3/400/300", "designer": "Karthik Raj",   "likes": 1540},
        {"img": "https://picsum.photos/seed/d4/400/300", "designer": "Priya Nair",    "likes": 760},
        {"img": "https://picsum.photos/seed/d5/400/300", "designer": "Rohan Das",     "likes": 2100},
        {"img": "https://picsum.photos/seed/d6/400/300", "designer": "Sana Khan",     "likes": 890},
        {"img": "https://picsum.photos/seed/d7/400/300", "designer": "Vikram Singh",  "likes": 1320},
        {"img": "https://picsum.photos/seed/d8/400/300", "designer": "Ananya Menon",  "likes": 1675},
    ]
    return render(request, 'landing/index.html', {"shots": shots})
