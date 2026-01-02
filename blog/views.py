from django.shortcuts import render

def index(request):
    context = {
        "cards": [
            {
                "title": "Introduction to Python",
                "subtitle": "Author: alex_code | 10/05/2023",
                "text": "Python is a powerful tool for development. In this article, we will cover the basics of syntax."
            },
            {
                "title": "Why is FastAPI better than Flask?",
                "subtitle": "Author: backend_master | 10/12/2023",
                "text": "A comparison of performance and ease of development between two popular frameworks."
            },
            {
                "title": "Top 5 Books for Programmers",
                "subtitle": "Author: alex_code | 11/01/2023",
                "text": "Article draft. Need to add Amazon links."
            },
            {
                "title": "How to Learn SQL in a Weekend",
                "subtitle": "Author: db_admin_99 | 11/05/2023",
                "text": "SQL is not as complex as it seems. We will break down SELECT, JOIN, and GROUP BY."
            }
        ]
    }

    return render(request, 'blog/index.html', context)

def about_view(request):
    context = {}

    return render(request, 'blog/about.html', context)

def contact_view(request):
    context = {}

    return render(request, 'blog/contact.html', context)