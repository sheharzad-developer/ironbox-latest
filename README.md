# 🏋️‍♂️ Ironbox - Premium Fitness Coaching Platform

A stunning, modern fitness website built with Django and Tailwind CSS, featuring a premium dark theme with glass morphism effects, smooth animations, and an unforgettable user experience.

![Ironbox Fitness Platform](https://img.shields.io/badge/Ironbox-Premium%20Fitness-blue?style=for-the-badge&logo=django)
![Django](https://img.shields.io/badge/Django-5.2.5-green?style=for-the-badge&logo=django)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.0-blue?style=for-the-badge&logo=tailwind-css)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)

## ✨ Features

### 🎨 **Premium Design System**
- **Dark theme** with deep slate backgrounds
- **Glass morphism effects** with backdrop blur
- **Gradient animations** throughout the site
- **Smooth hover effects** and micro-interactions
- **Professional typography** with gradient text
- **Mobile-first responsive** design

### 🚀 **Stunning Pages**
- **Hero Section** with animated floating particles
- **Programs Page** with premium program cards
- **Coaches Page** with elite coach profiles
- **Pricing Page** with feature comparison
- **Testimonials Page** with success stories
- **Contact Page** with professional form

### 🎯 **Interactive Elements**
- **Animated navigation** with glass effects
- **Hover animations** that lift and scale cards
- **Gradient buttons** with glow effects
- **Smooth scroll** animations
- **Intersection Observer** for scroll-triggered animations
- **Custom scrollbar** with gradient styling

### 📱 **Responsive Design**
- **Mobile-first** approach
- **Tablet optimized** layouts
- **Desktop enhanced** experiences
- **Touch-friendly** interactions
- **Cross-browser** compatibility

## 🛠️ Technology Stack

### Backend
- **Django 5.2.5** - Web framework
- **Python 3.8+** - Programming language
- **SQLite** - Database (development)
- **Django REST Framework** - API framework

### Frontend
- **Tailwind CSS** - Utility-first CSS framework
- **Font Awesome** - Icon library
- **Google Fonts (Inter)** - Typography
- **Vanilla JavaScript** - Interactive features

### Development Tools
- **Virtual Environment** - Python dependency management
- **Git** - Version control
- **VS Code** - Development environment

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Fitness
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   cd fitsite
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Visit the website**
   Open your browser and go to `http://127.0.0.1:8000/`

## 📁 Project Structure

```
Fitness/
├── fitsite/                    # Main Django project
│   ├── accounts/              # User authentication app
│   ├── nutrition/             # Nutrition tracking app
│   ├── pages/                 # Main pages app
│   │   ├── templates/
│   │   │   └── pages/
│   │   │       ├── base.html      # Base template with premium design
│   │   │       ├── home.html      # Hero landing page
│   │   │       ├── programs.html  # Programs showcase
│   │   │       ├── coaches.html   # Coach profiles
│   │   │       ├── pricing.html   # Pricing plans
│   │   │       ├── testimonials.html # Success stories
│   │   │       └── contact.html   # Contact form
│   │   └── views.py
│   ├── static/
│   │   ├── css/
│   │   │   └── site.css          # Premium custom styles
│   │   └── img/                  # Images and icons
│   ├── training/              # Training tracking app
│   ├── manage.py
│   └── requirements.txt
└── README.md
```

## 🎨 Design Features

### **Premium Dark Theme**
- Deep slate backgrounds (`#0f172a`)
- Glass morphism effects with backdrop blur
- Gradient text animations
- Neon glow effects on interactive elements

### **Color Palette**
- **Primary**: Blue to Purple gradients (`#3b82f6` to `#8b5cf6`)
- **Secondary**: Green to Emerald (`#22c55e` to `#10b981`)
- **Accent**: Pink to Rose (`#ec4899` to `#f43f5e`)
- **Neutral**: Slate grays (`#64748b` to `#1e293b`)

### **Typography**
- **Font Family**: Inter (Google Fonts)
- **Headings**: Black weight (900) with gradient text
- **Body**: Regular weight (400) with proper contrast
- **Responsive**: Scales from mobile to desktop

### **Animations**
- **Fade In**: Elements appear with smooth opacity transitions
- **Slide Up**: Content slides up from bottom
- **Float**: Subtle floating animations for background elements
- **Hover**: Scale and shadow effects on interactive elements
- **Glow**: Neon glow effects on buttons and cards

## 📱 Pages Overview

### **Home Page** (`/`)
- **Hero Section**: Animated gradient background with floating particles
- **Stats Section**: Key metrics with animated numbers
- **Features Section**: Premium feature cards with icons
- **Testimonials**: Success stories with gradient avatars
- **CTA Section**: Compelling call-to-action with trust indicators

### **Programs Page** (`/programs/`)
- **Program Cards**: 6 premium programs with unique descriptions
- **Categories**: Weight loss, muscle building, athletic performance, wellness
- **Feature Comparison**: Detailed feature matrix
- **Trust Indicators**: 30-day guarantee, no hidden fees

### **Coaches Page** (`/coaches/`)
- **Coach Profiles**: Elite coach cards with verification badges
- **Specializations**: Strength, cardio, nutrition, recovery coaches
- **Stats Display**: Years of experience, client count, success rate
- **Booking System**: Direct session booking functionality

### **Pricing Page** (`/pricing/`)
- **Pricing Cards**: 3-tier pricing with "Most Popular" badge
- **Feature Matrix**: Detailed comparison table
- **FAQ Section**: Common questions and answers
- **Trust Elements**: Money-back guarantee, cancel anytime

### **Testimonials Page** (`/testimonials/`)
- **Success Stories**: Real transformation testimonials
- **Statistics**: Average weight loss, muscle gain, success rate
- **Video Testimonials**: Embedded video content
- **Social Proof**: Star ratings and member counts

### **Contact Page** (`/contact/`)
- **Contact Form**: Professional form with enhanced fields
- **Contact Methods**: Email, phone, live chat options
- **Office Location**: Physical address and map
- **Social Media**: Platform links with hover effects

## 🔧 Customization

### **Colors**
Modify the color scheme in `static/css/site.css`:
```css
/* Primary gradients */
.text-gradient {
    background: linear-gradient(135deg, #667eea, #764ba2, #f093fb, #f5576c);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
```

### **Animations**
Customize animations in `base.html`:
```css
@keyframes float {
    0%, 100% { transform: translateY(0px) rotate(0deg); }
    50% { transform: translateY(-20px) rotate(5deg); }
}
```

### **Content**
Update page content in the respective template files:
- `pages/templates/pages/home.html` - Hero content
- `pages/templates/pages/programs.html` - Program descriptions
- `pages/templates/pages/coaches.html` - Coach information

## 🚀 Deployment

### **Production Setup**
1. **Environment Variables**
   ```bash
   DEBUG=False
   SECRET_KEY=your-secret-key
   ALLOWED_HOSTS=your-domain.com
   ```

2. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

3. **Database**
   ```bash
   python manage.py migrate
   ```

4. **Web Server**
   - **Gunicorn** for WSGI server
   - **Nginx** for reverse proxy
   - **PostgreSQL** for production database

### **Recommended Hosting**
- **Heroku** - Easy deployment with PostgreSQL
- **DigitalOcean** - VPS with full control
- **AWS** - Scalable cloud infrastructure
- **Vercel** - Frontend-focused deployment

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Django** - The web framework for perfectionists with deadlines
- **Tailwind CSS** - A utility-first CSS framework
- **Font Awesome** - The web's most popular icon set
- **Google Fonts** - Beautiful typography for the web

## 📞 Support

- **Email**: hello@ironbox.com
- **Phone**: +1 (555) 123-4567
- **Live Chat**: Available 24/7 on the website

---

**Built with ❤️ by the Ironbox Team**

*Transform your life with premium fitness coaching*
# ironbox-latest
