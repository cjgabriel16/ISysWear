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
Uniform(1, "DMMMSU Uniform Top", """XS: Bust 30-32", Waist 24-26"
S: Bust 32-34", Waist 26-28"
M: Bust 34-36", Waist 28-30"
L: Bust 36-39", Waist 30-33"
XL: Bust 39-42", Waist 33-36"
XXL: Bust 42-45", Waist 36-39"
XXXL: Bust 45-48", Waist 39-42"
""", "Female", "Type A", 450.00, 25,
            "Official DMMMSU uniform top for female students."),


Uniform(2, "DMMMSU Uniform Top", """XS: Bust 30-32", Waist 24-26"
S: Bust 32-34", Waist 26-28"
M: Bust 34-36", Waist 28-30"
L: Bust 36-39", Waist 30-33"
XL: Bust 39-42", Waist 33-36"
XXL: Bust 42-45", Waist 36-39"
XXXL: Bust 45-48", Waist 39-42"
""", "Male", "Type A", 450.00, 20,
            "Official DMMMSU uniform top for male students."),


    Uniform(3, "CIS Tuesday Uniform", """XS: Bust 32-34", Waist 25-27"
S: Bust 34-36", Waist 27-29"
M: Bust 36-38", Waist 29-31"
L: Bust 38-41", Waist 31-34"
XL: Bust 41-44", Waist 34-37"
XXL: Bust 44-47", Waist 37-40"
XXXL: Bust 47-50", Waist 40-43"
""", "Female", "Type A", 650.00, 15,
            "CIS Tuesday uniform for female students."),


    Uniform(4, "CIS Tuesday Uniform", """XS: Chest 34-36", Waist 28-30"
S: Chest 36-38", Waist 30-32"
M: Chest 38-40", Waist 32-34"
L: Chest 40-43", Waist 34-36"
XL: Chest 43-46", Waist 36-39"
XXL: Chest 46-49", Waist 39-42"
XXXL: Chest 49-52", Waist 42-45"
""", "Male", "Type A", 650.00, 15,
            "CIS Tuesday uniform for male students."),


    Uniform(5, "CIS Uniform Bottom", """XS: Waist 24-26", Hips 32-34"
S: Waist 26-28", Hips 34-36"
M: Waist 28-30", Hips 36-38"
L: Waist 30-33", Hips 38-41"
XL: Waist 33-36", Hips 41-44"
XXL: Waist 36-39", Hips 44-47"
XXXL: Waist 39-42", Hips 47-50"
""", "Female", "Slacks", 450.00, 22,
            "Official CIS bottom uniform for female students."),


    Uniform(6, "CIS Uniform Bottom", """XS: Waist 26-28", Hips 34-36"
S: Waist 28-30", Hips 36-38"
M: Waist 30-32", Hips 38-40"
L: Waist 32-35", Hips 40-43"
XL: Waist 35-38", Hips 43-46"
XXL: Waist 38-41", Hips 46-49"
XXXL: Waist 41-44", Hips 49-52"
""", "Male", "Slacks", 450.00, 18,
            "Official CIS bottom uniform for male students."),


    Uniform(7, "CIS Wednesday Uniform", "XSmall, Small, Medium, Large, XL, XXL, XXXL", "Unisex", "Polo", 450.00, 20,
            "CIS Wednesday uniform."),


    Uniform(8, "CIS Thursday Uniform", "XSmall, Small, Medium, Large, XL, XXL, XXXL", "Unisex", "Polo", 450.00, 20,
            "CIS Thursday uniform."),


    Uniform(9, "DMMMSU Lanyard", "one size only", "Unisex", "ID Lace", 65.00, 100,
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
