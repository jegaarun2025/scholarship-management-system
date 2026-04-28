from flask import Flask, render_template_string, request
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder
if not os.path.exists('uploads'):
    os.makedirs('uploads')

# 🎓 Engineering Courses
courses = [
    "Computer Science Engineering",
    "Mechanical Engineering",
    "Civil Engineering",
    "Electrical Engineering",
    "Electronics & Communication",
    "Artificial Intelligence",
    "Data Science",
    "Information Technology",
    "Biomedical Engineering",
    "Chemical Engineering",
    "Aerospace Engineering",
    "Automobile Engineering"
]

# 📚 Scholarships
scholarships = [
    {"name": "School Merit Scholarship", "min_age": 15, "max_age": 18, "class": "12th", "amount": "₹40,000"},
    {"name": "Undergraduate Engineering Grant", "min_age": 17, "max_age": 22, "class": "1st Year", "amount": "₹60,000"},
    {"name": "Second Year Excellence Award", "min_age": 18, "max_age": 23, "class": "2nd Year", "amount": "₹65,000"},
    {"name": "Third Year Innovation Grant", "min_age": 19, "max_age": 24, "class": "3rd Year", "amount": "₹70,000"},
    {"name": "Final Year Project Scholarship", "min_age": 20, "max_age": 25, "class": "4th Year", "amount": "₹80,000"},
    {"name": "Women in STEM Scholarship", "min_age": 17, "max_age": 25, "class": "All", "amount": "₹75,000"},
    {"name": "Rural Student Aid", "min_age": 15, "max_age": 25, "class": "All", "amount": "₹50,000"},
    {"name": "International Study Grant", "min_age": 18, "max_age": 26, "class": "All", "amount": "₹1,20,000"},
    {"name": "Sports Excellence Scholarship", "min_age": 16, "max_age": 25, "class": "All", "amount": "₹55,000"},
    {"name": "Minority Community Scholarship", "min_age": 15, "max_age": 25, "class": "All", "amount": "₹45,000"},
    {"name": "Economically Weaker Section Aid", "min_age": 15, "max_age": 25, "class": "All", "amount": "₹50,000"},
    {"name": "Disability Support Scholarship", "min_age": 15, "max_age": 30, "class": "All", "amount": "₹70,000"},
    {"name": "Tech Innovation Scholarship", "min_age": 18, "max_age": 24, "class": "3rd Year", "amount": "₹90,000"},
    {"name": "Startup Idea Funding", "min_age": 19, "max_age": 26, "class": "4th Year", "amount": "₹1,50,000"},
    {"name": "Research Excellence Grant", "min_age": 20, "max_age": 28, "class": "PG", "amount": "₹2,00,000"},
    {"name": "AI & Data Science Scholarship", "min_age": 18, "max_age": 25, "class": "All", "amount": "₹85,000"},
    {"name": "Green Energy Scholarship", "min_age": 18, "max_age": 25, "class": "All", "amount": "₹75,000"},
    {"name": "Cyber Security Scholarship", "min_age": 18, "max_age": 25, "class": "All", "amount": "₹80,000"}
]

# 🌐 HTML TEMPLATE
template = """
<!DOCTYPE html>
<html>
<head>
<title>Scholarship Portal</title>
<script src="https://cdn.tailwindcss.com"></script>

<style>
body {
    background: linear-gradient(135deg, #141E30, #243B55);
}
.glass {
    background: rgba(255,255,255,0.1);
    backdrop-filter: blur(10px);
    border-radius: 20px;
}
</style>
</head>

<body class="text-white p-6">

<h1 class="text-4xl text-center mb-8 font-bold">🎓 Smart Scholarship Portal</h1>

<!-- 🔍 FILTER -->
<div class="glass p-6 mb-8">
<form method="POST" action="/filter" class="grid md:grid-cols-3 gap-4">

<input type="number" name="age" placeholder="Enter Age"
class="p-2 rounded text-black" required>

<input type="text" name="class" placeholder="Enter Class (12th / 1st Year)"
class="p-2 rounded text-black" required>

<button class="bg-blue-500 p-2 rounded">Find Eligible Scholarships</button>

</form>
</div>

<!-- 🎓 SCHOLARSHIPS -->
<div class="grid md:grid-cols-3 gap-6 mb-10">
{% for s in scholarships %}
<div class="glass p-5 hover:scale-105 transition">
<h2 class="text-xl">{{s.name}}</h2>
<p>Age: {{s.min_age}} - {{s.max_age}}</p>
<p>Class: {{s.class}}</p>
<p class="text-green-400 font-bold">{{s.amount}}</p>
</div>
{% endfor %}
</div>

<!-- 🎯 RESULTS -->
{% if filtered is not none %}
<h2 class="text-2xl mb-4">Eligible Scholarships:</h2>

{% if filtered|length > 0 %}
    {% for s in filtered %}
    <div class="glass p-3 mb-2">
        {{s.name}} - {{s.amount}}
    </div>
    {% endfor %}
{% else %}
    <div class="glass p-3 text-red-400 font-bold">
        ❌ No scholarships are eligible for your criteria
    </div>
{% endif %}

{% endif %}

<!-- 📝 APPLY FORM -->
<div class="glass p-6">
<h2 class="text-2xl mb-4">Apply Now</h2>

<form method="POST" action="/apply" enctype="multipart/form-data" class="space-y-4">

<input type="text" name="name" placeholder="Your Name" class="p-2 rounded text-black w-full" required>

<input type="number" name="age" placeholder="Your Age" class="p-2 rounded text-black w-full" required>

<input type="text" name="class" placeholder="Your Class" class="p-2 rounded text-black w-full" required>

<select name="course" class="p-2 rounded text-black w-full">
{% for c in courses %}
<option>{{c}}</option>
{% endfor %}
</select>

<input type="file" name="document" class="p-2 bg-white text-black w-full" required>

<button class="bg-green-500 px-4 py-2 rounded">Submit Application</button>

</form>
</div>

{% if message %}
<div class="mt-6 text-center text-xl text-yellow-300">
{{message}}
</div>
{% endif %}

</body>
</html>
"""

# 🏠 HOME
@app.route('/')
def home():
    return render_template_string(template,
                                  scholarships=scholarships,
                                  courses=courses,
                                  filtered=None,
                                  message=None)

# 🔍 FILTER FUNCTION
@app.route('/filter', methods=['POST'])
def filter_data():
    age = int(request.form.get('age', 0))
    student_class = request.form.get('class', '').strip().lower()

    filtered = [
        s for s in scholarships
        if (s['min_age'] <= age <= s['max_age']) and
           (s['class'].lower() == student_class or s['class'].lower() == "all")
    ]

    return render_template_string(template,
                                  scholarships=scholarships,
                                  courses=courses,
                                  filtered=filtered,
                                  message=None)

# 📝 APPLY FUNCTION
@app.route('/apply', methods=['POST'])
def apply():
    name = request.form['name']
    age = request.form['age']
    student_class = request.form['class']
    course = request.form['course']
    file = request.files['document']

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        message = f"✅ {name} applied successfully!"
    else:
        message = "❌ Upload failed!"

    return render_template_string(template,
                                  scholarships=scholarships,
                                  courses=courses,
                                  filtered=None,
                                  message=message)

# ▶ RUN
if __name__ == '__main__':
    app.run(debug=True)