from typing import Any
from blog.models import Post,Category
from django.core.management.base import BaseCommand
import random


class Command(BaseCommand):
    help = 'this command inserts post data'

    def handle(self, *args: Any , **options: Any):

        # delete existing data
        Post.objects.all().delete()
        
        titles = [
            "Master Python: A Beginner's Complete Guide",
            "Top AI Tools to Boost Productivity",
            "Step-by-Step Guide to Build Your Tech Career",
            "Top Programming Languages in 2025 You Must Learn",
            "Getting Started with Django for Web Development",
            "Artificial Intelligence Trends You Should Know",
            "Latest Technology Updates in 2025",
            "Problem Solving Strategies for Coding Interviews",
            "Advanced Python Techniques for Efficient Coding",
            "Understanding Machine Learning Basics",
            "How to Excel in Your IT Career",
            "Exploring the Latest Gadgets and Tech Devices",
            "AI Applications Transforming Daily Life",
            "Coding Challenges: Tips to Solve Like a Pro",
            "Creating Responsive Forms with Django",
            "Must-Know Python Libraries for Developers",
            "AI vs Human Intelligence: What You Should Know",
            "Avoid These Common Career Mistakes",
            "Emerging Technology Trends to Follow",
            "Ultimate Guide for Problem-Solving in Interviews"
        ]

        contents = [
            
            "Python is one of the most popular programming languages. It is beginner-friendly and easy to read. You can use it for web development, data analysis, and automation. Daily practice helps you improve faster. This guide will help you start coding effectively.",

            "Artificial Intelligence is rapidly transforming workplaces. Tools like ChatGPT, MidJourney, and DALL-E enhance productivity. Learning AI tools can simplify daily tasks. Understanding how to integrate AI into projects is crucial. This post covers the top AI tools to know.",

            "Building a tech career requires planning and skill development. Start by learning programming languages and frameworks. Work on real-world projects to gain experience. Networking and continuous learning are essential. This post guides you to develop a strong career path.",

            "Programming languages evolve every year. Python, JavaScript, Go, and Rust are trending in 2025. Choosing the right language depends on your projects. Learning multiple languages increases flexibility. This post highlights the must-learn languages.",

            "Django is a high-level Python web framework. It simplifies web application development. You can manage models, views, and templates easily. Built-in admin panel and authentication are convenient. This post explains how to start with Django.",

            "AI is not just a buzzword, it drives innovation. Understanding AI trends helps stay ahead. Machine Learning, NLP, and Computer Vision are key fields. AI adoption improves business processes and products. This post outlines current AI trends in 2025.",

            "Technology evolves at a rapid pace. New gadgets and software are released every month. Keeping updated helps professionals stay competitive. Learning about innovations opens new opportunities. This post shares the latest tech updates.",

            "Problem-solving is a core skill for developers. It involves logical thinking and algorithm design. Regular practice improves efficiency in coding interviews. Breaking down problems into smaller steps helps solve them easily. This post explains strategies for problem-solving.",

            "Advanced Python techniques can improve productivity. Using decorators, generators, and list comprehensions are powerful. These techniques reduce code length and complexity. Proper implementation improves performance. This post covers advanced tips for Python.",

            "Machine Learning enables computers to learn from data. Beginners should start with regression and classification. Hands-on projects enhance understanding. Understanding ML algorithms is crucial for developers. This post introduces the basics of Machine Learning.",

            "IT career growth requires skill and planning. Upskilling with new frameworks is essential. Gaining certifications and building a portfolio helps. Mentorship and networking accelerate growth. This post provides tips for IT career advancement.",

            "Technology gadgets make life smarter and convenient. Smartphones, smartwatches, and AI devices are trending. Exploring gadgets enhances tech knowledge. Innovative gadgets increase productivity and efficiency. This post reviews the latest gadgets of 2025.",

            "AI applications are transforming everyday life. Smart assistants, recommendation systems, and automation are common. Learning how AI works improves practical skills. AI tools can simplify complex tasks effectively. This post explains real-world AI applications.",

            "Solving coding challenges requires strategy. Understand the problem thoroughly before coding. Break it into smaller parts for easier solutions. Practice regularly to improve speed and accuracy. This post provides tips to tackle challenges efficiently.",

            "Creating responsive forms with Django is simple. Forms collect and validate user input effectively. Django provides built-in form handling and templates. Custom CSS enhances user experience. This post guides you to create forms step-by-step.",

            "Python libraries save development time and effort. Libraries like Pandas, NumPy, Requests, and Matplotlib are essential. They provide ready-made functions and utilities. Learning libraries increases productivity. This post lists must-know Python libraries.",

            "AI vs Human Intelligence is a hot topic. AI can process data quickly but lacks creativity. Humans have intuition and problem-solving ability. Understanding differences is important for AI projects. This post compares AI and human intelligence.",

            "Career mistakes can slow growth. Common errors include lack of planning and skill stagnation. Networking and continuous learning prevent mistakes. Avoiding shortcuts ensures long-term success. This post advises on avoiding career mistakes.",

            "Emerging tech trends shape the future of industry. Cloud computing, AI, and blockchain are driving innovation. Staying updated improves employability. Experimenting with new tech builds expertise. This post highlights future technology trends.",

            "Interview problem-solving requires preparation. Mastering algorithms and data structures is crucial. Practicing coding challenges improves efficiency. Debugging and optimization skills are important. This post guides interview problem-solving techniques."
        ]

        img_urls=[
            "https://picsum.photos/id/10/800/400",
            "https://picsum.photos/id/2/800/400",
            "https://picsum.photos/id/3/800/400",
            "https://picsum.photos/id/4/800/400",
            "https://picsum.photos/id/20/800/400",
            "https://picsum.photos/id/23/800/400",
            "https://picsum.photos/id/36/800/400",
            "https://picsum.photos/id/42/800/400",
            "https://picsum.photos/id/48/800/400",
            "https://picsum.photos/id/57/800/400",
            "https://picsum.photos/id/58/800/400",
            "https://picsum.photos/id/63/800/400",
            "https://picsum.photos/id/60/800/400",
            "https://picsum.photos/id/75/800/400",
            "https://picsum.photos/id/84/800/400",
            "https://picsum.photos/id/96/800/400",
            "https://picsum.photos/id/119/800/400",
            "https://picsum.photos/id/250/800/400",
            "https://picsum.photos/id/249/800/400",
            "https://picsum.photos/id/280/800/400",
        ]
        
        categories = Category.objects.all()
        for title , content , img_url in zip(titles,contents,img_urls):
            category = random .choice(categories)
            Post.objects.create(title=title,content=content,img_url=img_url,category=category)
        
        self.stdout.write(self.style.SUCCESS("completed inserting Data"))
