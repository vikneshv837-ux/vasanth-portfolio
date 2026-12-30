import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'vasanth_portfolio_secret_2024'

# Temporary in-memory storage for contact messages
messages = []

# ─── Projects Data ─────────────────────────────────────────────────────────────
projects = [
    {
        'id': 1,
        'title': 'E-Commerce Website',
        'category': 'Frontend',
        'description': 'A fully responsive online shopping platform with product listings, cart functionality, and smooth checkout UX built with vanilla web technologies.',
        'technologies': ['HTML5', 'CSS3', 'JavaScript'],
        'icon': '🛒',
        'color': '#00d4ff',
        'link': ''
    },
    {
        'id': 2,
        'title': 'Responsive Portfolio',
        'category': 'Frontend',
        'description': 'A sleek personal portfolio website with animated sections, dark theme, scroll effects, and fully responsive layout across all screen sizes.',
        'technologies': ['HTML5', 'CSS3', 'JavaScript'],
        'icon': '💼',
        'color': '#a855f7',
        'link': '#'
    },
    {
        'id': 3,
        'title': 'Women Dress Store',
        'category': 'Frontend',
        'description': 'An elegant women\'s fashion e-commerce site with product catalog, filtering, order forms, and a pink-themed responsive design.',
        'technologies': ['HTML5', 'CSS3', 'Flask', 'Jinja2'],
        'icon': '👗',
        'color': '#f472b6',
        'link': 'https://github.com/vikneshv837-ux/trends-shop.git'
    },
    {
        'id': 4,
        'title': 'Flask Blog Application',
        'category': 'Backend',
        'description': 'A full-featured blog platform with user authentication, CRUD operations for posts, comments, tags, and a clean admin dashboard.',
        'technologies': ['Python', 'Flask', 'SQLite', 'Jinja2'],
        'icon': '📝',
        'color': '#22c55e',
        'link': '#'
    },
    {
        'id': 5,
        'title': 'plumbing project',
        'category': 'Backend',
        'description': 'The website allows customers to explore different plumbing services, book appointments, and contact emergency support. It focuses on clean UI design, smooth navigation, and real-time service requests.',
        'technologies': ['Python', 'Django', 'PostgreSQL', 'JWT'],
        'icon': '🔐',
        'color': '#f59e0b',
        'link': 'https://github.com/vikneshv837-ux/plumbing-project.git'
    },
    {
        'id': 6,
        'title': 'REST API with Flask',
        'category': 'Backend',
        'description': 'A RESTful API backend with full CRUD endpoints, JWT authentication, rate limiting, Swagger documentation, and PostgreSQL integration.',
        'technologies': ['Python', 'Flask', 'REST', 'PostgreSQL'],
        'icon': '⚡',
        'color': '#ef4444',
        'link': '#'
    },
    {
        'id': 7,
        'title': 'LearnWeb – SEO & Digital Marketing Learning Platform',
        'category': 'Digital Marketing & SEO',
        'description': 'Developed and managed a Digital Marketing and SEO learning platform with WordPress. Performed keyword research, content optimization, On-Page SEO, and optimized Meta Tags, Sitemap, Robots.txt, images, and page speed using Google Search Console and Google Analytics.',
        'technologies': ['WordPress', 'On-Page SEO', 'Keyword Research', 'Google Analytics', 'Google Search Console'],
        'icon': '📈',
        'color': '#22c55e',
        'link': 'https://learnweb.unaux.com/'
    },
]

# ─── Skills Data ───────────────────────────────────────────────────────────────
skills_categories = [
    {
        'category': 'Frontend Development',
        'icon': '🎨',
        'skills': [
            {'name': 'HTML5',          'level': 95, 'icon': '🌐', 'color': '#e34f26'},
            {'name': 'CSS3',           'level': 90, 'icon': '🎨', 'color': '#264de4'},
            {'name': 'JavaScript',     'level': 85, 'icon': '⚡', 'color': '#f7df1e'},
            {'name': 'React',          'level': 85, 'icon': '⚛️', 'color': '#61dafb'},
            {'name': 'Tailwind CSS',   'level': 88, 'icon': '🌊', 'color': '#38bdf8'},
        ]
    },
    {
        'category': 'Backend Development',
        'icon': '⚡',
        'skills': [
            {'name': 'Python',         'level': 88, 'icon': '🐍', 'color': '#3776ab'},
            {'name': 'Flask',          'level': 82, 'icon': '🔥', 'color': '#00d4ff'},
            {'name': 'Django',         'level': 78, 'icon': '🦾', 'color': '#092e20'},
            {'name': '.NET Core',      'level': 75, 'icon': '🔮', 'color': '#512bd4'},
        ]
    },
    {
        'category': 'Database & Cloud',
        'icon': '🗄️',
        'skills': [
            {'name': 'MySQL',          'level': 85, 'icon': '🐬', 'color': '#4479a1'},
            {'name': 'MSSQL',          'level': 80, 'icon': '🗄️', 'color': '#cc292b'},
            {'name': 'Firebase',       'level': 78, 'icon': '🔥', 'color': '#ffca28'},
        ]
    },
    {
        'category': 'Automation & Workflows',
        'icon': '⚙️',
        'skills': [
            {'name': 'n8n Automation', 'level': 85, 'icon': '⚡', 'color': '#ff6d5a'},
        ]
    },
    {
        'category': 'SEO & Analytics',
        'icon': '🔍',
        'skills': [
            {'name': 'On-Page SEO',           'level': 90, 'icon': '📄', 'color': '#22c55e'},
            {'name': 'Off-Page SEO',          'level': 85, 'icon': '🔗', 'color': '#10b981'},
            {'name': 'Technical SEO',         'level': 84, 'icon': '🛠️', 'color': '#00d4ff'},
            {'name': 'Keyword Research',      'level': 88, 'icon': '🔑', 'color': '#f59e0b'},
            {'name': 'Google Analytics',      'level': 85, 'icon': '📊', 'color': '#e37400'},
            {'name': 'Google Search Console', 'level': 86, 'icon': '📈', 'color': '#4285f4'},
        ]
    },
    {
        'category': 'Digital Marketing & Tools',
        'icon': '📣',
        'skills': [
            {'name': 'Google Ads',       'level': 84, 'icon': '🎯', 'color': '#4285f4'},
            {'name': 'Meta Ads Manager', 'level': 82, 'icon': '📱', 'color': '#1877f2'},
            {'name': 'Mailchimp',        'level': 80, 'icon': '✉️', 'color': '#ffe01b'},
            {'name': 'WordPress',        'level': 85, 'icon': '📝', 'color': '#21759b'},
            {'name': 'Canva',            'level': 86, 'icon': '🎨', 'color': '#00c4cc'},
            {'name': 'CapCut',           'level': 80, 'icon': '🎬', 'color': '#a855f7'},
        ]
    }
]

# ─── Qualification Data ────────────────────────────────────────────────────────
qualifications = [
    {
        'type': 'education',
        'title': 'Higher Secondary Certificate (HSC)',
        'institution': 'Amir jamal her secondary school',
        'year': '2019 – 2020',
        'description': 'Completed Higher Secondary Certificate (HSC) education.',
        'icon': '🎓'
    },
    {
        'type': 'education',
        'title': 'Diploma in Electrical and Electronics Engineering',
        'institution': 'Scad College of polytechnic',
        'year': '2020 – 2022',
        'description': 'Completed Diploma in Electrical and Electronics Engineering (DEEE) with practical technical training.',
        'icon': '📚'
    },
    {
        'type': 'certification',
        'title': 'Full Stack Web Development',
        'institution': 'Elysium Academy',
        'year': '2025',
        'description': 'Completed the Full Stack Web Development course. Learned HTML, CSS, JavaScript, Python, Django, and MySQL, and built hands-on web application projects.',
        'icon': '🏆'
    }, 
    {
        'type': 'experience',
        'title': 'Full Stack Developer Intern',
        'institution': 'VCFE Global Solutions',
        'year': '2026',
        'description': 'Worked as a Full Stack Developer Intern for 3 months. Worked on live projects using React, Firebase, .NET Core, and MSSQL.',
        'icon': '💼'
    },
    {
        'type': 'certification',
        'title': 'Digital Marketing & SEO Course',
        'institution': 'Elysium Academy',
        'year': '2026 (3 Months)',
        'description': 'Completed the 3-month Digital Marketing & SEO course. Learned On-Page, Off-Page, and Technical SEO, Google Analytics, Google Search Console, and SEO tools including Ubersuggest, Ahrefs, and Semrush.',
        'icon': '🏆'
    },
    {
        'type': 'experience',
        'title': 'SEO Executive',
        'institution': 'Raminfotech Laptop Service Chennai Pvt. Ltd.',
        'year': '07/09/2026 – Present',
        'description': 'Joined on 07/09/2026 and currently working as an SEO Executive.',
        'icon': '💼'
    },
]

# ─── Routes ────────────────────────────────────────────────────────────────────

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/projects')
def projects_page():
    return render_template('projects.html', projects=projects)

@app.route('/skills')
def skills_page():
    return render_template('skills.html', skills_categories=skills_categories)

@app.route('/qualification')
def qualification():
    return render_template('qualification.html', qualifications=qualifications)

def send_contact_email(contact_data):
    target_email = "vikneshvasanth@gmail.com"
    smtp_user = os.environ.get('SMTP_USER')
    smtp_pass = os.environ.get('SMTP_PASSWORD')
    smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', 587))

    if smtp_user and smtp_pass:
        try:
            msg = MIMEMultipart()
            msg['From'] = smtp_user
            msg['To'] = target_email
            msg['Subject'] = f"Portfolio Contact: {contact_data['subject']} - from {contact_data['name']}"
            
            body = f"Name: {contact_data['name']}\nEmail: {contact_data['email']}\nSubject: {contact_data['subject']}\n\nMessage:\n{contact_data['message']}"
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.sendmail(smtp_user, target_email, msg.as_string())
            server.quit()
        except Exception as e:
            print(f"Error sending email via SMTP: {e}")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        contact_data = {
            'name': request.form.get('name'),
            'email': request.form.get('email'),
            'subject': request.form.get('subject', 'No Subject'),
            'message': request.form.get('message'),
        }
        messages.append(contact_data)
        send_contact_email(contact_data)
        flash(f"Thank you {contact_data['name']}! Your message has been sent to vikneshvasanth@gmail.com.", 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)
