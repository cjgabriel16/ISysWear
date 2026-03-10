from django.shortcuts import render


# simple container to mimic a model instance for demo purposes
class Uniform:
    def __init__(self, id, name, size, gender, type, price, stock, description="", image=None):
        self.id = id
        self.name = name
        self.size = size
        self.gender = gender
        self.color = type
        self.price = price
        self.stock = stock
        self.description = description
        self.image = image

    # the template expects these methods to exist
    def get_size_display(self):
        return self.size if self.size else ""

    def get_gender_display(self):
        return self.gender if self.gender else ""


# a handful of sample uniforms used throughout the site
SAMPLE_UNIFORMS = [
    Uniform(1, "DMMMSU Uniform Top", "Size may vary", "Female", "Type A", 450.00, 25,
            "Official DMMMSU uniform top for female students."),
    Uniform(2, "DMMMSU Uniform Top", "Size may vary", "Male", "Type A", 450.00, 20,
            "Official DMMMSU uniform top for male students."),
    Uniform(3, "CIS Tuesday Uniform", "Size may vary", "Female", "Type A", 650.00, 15,
            "CIS Tuesday uniform for female students."),
    Uniform(4, "CIS Tuesday Uniform", "Size may vary", "Male", "Type A", 650.00, 15,
            "CIS Tuesday uniform for male students."),
    Uniform(5, "CIS Uniform Bottom", "Size may vary", "Female", "Slacks", 450.00, 22,
            "Official CIS bottom uniform for female students."),
    Uniform(6, "CIS Uniform Bottom", "Size may vary", "Male", "Slacks", 450.00, 18,
            "Official CIS bottom uniform for male students."),
    Uniform(7, "CIS Wednesday Uniform", "XS, S, M, L, XL, XXL, XXXL", "Unisex", "Polo", 450.00, 20,
            "CIS Wednesday uniform."),
    Uniform(8, "CIS Thursday Uniform", "XS, S, M, L, XL, XXL, XXXL", "Unisex", "Polo", 450.00, 20,
            "CIS Thursday uniform."),
    Uniform(9, "DMMMSU Lanyard", "One size", "Unisex", "ID Lace", 65.00, 100,
            "DMMMSU official and latest lanyard."),
]


def home(request):
    # show first 4 uniforms as featured to save space
    context = {"featured_uniforms": SAMPLE_UNIFORMS[:4]}
    return render(request, 'pages/home.html', context)


def uniforms(request):
    # filterable list of uniforms
    sizes = sorted({u.size for u in SAMPLE_UNIFORMS})
    gender_codes = sorted({u.gender for u in SAMPLE_UNIFORMS})
    GENDER_CHOICES = [(g, g) for g in gender_codes]

    selected_size = request.GET.get('size', '')
    selected_gender = request.GET.get('gender', '')

    filtered = SAMPLE_UNIFORMS
    if selected_size:
        filtered = [u for u in filtered if u.size == selected_size]
    if selected_gender:
        filtered = [u for u in filtered if u.gender == selected_gender]

    context = {
        "uniforms": filtered,
        "sizes": sizes,
        "GENDER_CHOICES": GENDER_CHOICES,
        "selected_size": selected_size,
        "selected_gender": selected_gender,
    }
    return render(request, 'pages/uniforms.html', context)


def uniform_detail(request, pk):
    # find matching sample by id, fall back to None
    uniform = next((u for u in SAMPLE_UNIFORMS if u.id == pk), None)
    return render(request, 'pages/uniformDetails.html', {'uniform': uniform})
