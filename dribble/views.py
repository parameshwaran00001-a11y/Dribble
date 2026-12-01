from django.shortcuts import render


def home(request):

    designs = [
        {
            'title': 'Creative Website Design',
            'designer': 'Arun Kumar',
            'likes': 245,
            'image': 'https://images.unsplash.com/photo-1467232004584-a241de8bcf5d'
        },
        {
            'title': 'Mobile App UI',
            'designer': 'Priya Sharma',
            'likes': 189,
            'image': 'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9'
        },
        {
            'title': 'Creative Branding',
            'designer': 'Rahul Design',
            'likes': 320,
            'image': 'https://images.unsplash.com/photo-1558655146-d09347e92766'
        },
        {
            'title': 'Dashboard Design',
            'designer': 'Design Studio',
            'likes': 156,
            'image': 'https://images.unsplash.com/photo-1460925895917-afdab827c52f'
        },
        {
            'title': 'Modern Workspace',
            'designer': 'Vijay Kumar',
            'likes': 210,
            'image': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085'
        },
        {
            'title': 'Creative Illustration',
            'designer': 'Ananya',
            'likes': 275,
            'image': 'https://images.unsplash.com/photo-1558655146-9f40138edfeb'
        },
    ]

    return render(request, 'dribble/home.html', {'designs': designs})