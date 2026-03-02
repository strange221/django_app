from django.shortcuts import render, redirect, get_object_or_404
from .models import Booking

DESTINATIONS = [
    {"name": "Munnar",   "desc": "Breathtaking tea plantations and misty mountains.",   "img": "https://images.unsplash.com/photo-1502126324834-38f8e02d7160"},
    {"name": "Alleppey", "desc": "Serene backwaters and luxury houseboat cruises.",     "img": "https://images.unsplash.com/photo-1593693397690-362ae9666ec2"},
    {"name": "Thekkady", "desc": "Wild elephants and spice-scented air in Periyar.",    "img": "https://images.unsplash.com/photo-1626084365551-705b64c676d5"},
    {"name": "Varkala",  "desc": "Stunning red cliffs overlooking the Arabian Sea.",    "img": "https://images.unsplash.com/photo-1512351735230-a07ebdf5b5e1"},
]

def index(request):
    return render(request, 'index.html', {'destinations': DESTINATIONS})

def booking(request):
    if request.method == 'POST':
        name  = request.POST.get('name')
        place = request.POST.get('destination')
        date  = request.POST.get('date')
        Booking.objects.create(name=name, destination=place, date=date)
        return render(request, 'success.html', {'name': name, 'place': place, 'date': date})
    return render(request, 'booking.html')

def contact(request):
    return render(request, 'contact.html')

def admin_panel(request):
    all_bookings = Booking.objects.all()
    return render(request, 'admin_panel.html', {'bookings': all_bookings})

def delete_booking(request, id):
    booking = get_object_or_404(Booking, id=id)
    booking.delete()
    return redirect('admin_panel')