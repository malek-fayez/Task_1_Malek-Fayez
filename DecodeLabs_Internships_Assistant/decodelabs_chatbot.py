# DecodeLabs AI Internship Assistant Chatbot


# -------------------------------------------------
# Project 1: Rule-Based AI Chatbot
# -------------------------------------------------
# This project is a simple rule-based chatbot developed using Python.
# The chatbot responds to predefined user inputs using basic control flow,
# conditions, loops, and keyword matching.
#
# It can handle greetings, provide information about DecodeLabs internship
# fields, show a help menu, remember the user's name during the session,
# and exit when the user enters commands such as bye, exit, or quit.
#
# This project demonstrates the foundation of AI logic before moving to
# machine learning models.
# -------------------------------------------------


print("Bot: Welcome to DecodeLabs Internship Assistant.")
print("Bot: I can help you explore available internship fields.")
print("Bot: Type 'help' to see what you can ask.")
print("Bot: Type 'bye', 'exit', or 'quit' to stop the chatbot.")

user_name = input("Bot: What is your name? ").strip()

if user_name == "":
    user_name = "Intern"

print(f"Bot: Nice to meet you, {user_name}!")


exit_commands = ["bye", "exit", "quit", "stop", "goodbye"]


def show_help():
    print("""
Bot: You can ask me about:
- available internships
- artificial intelligence
- full stack development
- frontend development
- backend development
- python programming
- data science
- data analytics
- cloud computing
- cyber security
- devops
- digital marketing
- beginner advice
- company info

Example questions:
- What internships are available?
- Tell me about AI
- What is frontend development?
- Which track is good for beginners?
- What is DecodeLabs?
""")


def get_response(user_input):
    # Greetings
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return f"Hello, {user_name}! How can I help you today?"

    # Company information
    elif "decodelabs" in user_input or "company" in user_input:
        return "DecodeLabs provides internship opportunities in different technology fields such as AI, web development, data, cloud, cyber security, DevOps, and digital marketing."

    # Available internships
    elif "internship" in user_input or "internships" in user_input or "fields" in user_input or "tracks" in user_input or "available" in user_input:
        return """DecodeLabs offers internships in:
1. Artificial Intelligence
2. Full Stack Development
3. Frontend Development
4. Backend Development
5. Python Programming
6. Data Science
7. Data Analytics
8. Cloud Computing
9. Cyber Security
10. DevOps
11. Digital Marketing"""

    # Artificial Intelligence
    elif "artificial intelligence" in user_input or " ai " in f" {user_input} " or "machine learning" in user_input or "chatbot" in user_input:
        return "Artificial Intelligence focuses on building systems that can perform tasks that usually need human intelligence, such as prediction, classification, automation, and chatbot development."

    # Full Stack Development
    elif "full stack" in user_input or "fullstack" in user_input:
        return "Full Stack Development covers both frontend and backend development. It helps interns build complete web applications, including user interfaces, server logic, databases, and APIs."

    # Frontend Development
    elif "frontend" in user_input or "front end" in user_input or "html" in user_input or "css" in user_input or "javascript" in user_input:
        return "Frontend Development focuses on the part of a website or application that users see and interact with. It includes HTML, CSS, JavaScript, responsive design, and user interface development."

    # Backend Development
    elif "backend" in user_input or "back end" in user_input or "server" in user_input or "api" in user_input or "database" in user_input:
        return "Backend Development focuses on the server-side part of applications. It includes APIs, databases, authentication, business logic, and data processing."

    # Python Programming
    elif "python" in user_input or "programming" in user_input:
        return "Python Programming focuses on variables, conditions, loops, functions, files, and problem solving. It is a strong starting point for beginners because Python is used in AI, data science, automation, and backend development."

    # Data Science
    elif "data science" in user_input or "machine learning" in user_input or "predictive" in user_input or "model" in user_input:
        return "Data Science focuses on extracting insights from data using programming, statistics, visualization, and machine learning. It is useful for solving data-driven problems."

    # Data Analytics
    elif "data analytics" in user_input or "analytics" in user_input or "dashboard" in user_input or "charts" in user_input or "excel" in user_input or "sql" in user_input:
        return "Data Analytics focuses on collecting, cleaning, analyzing, and presenting data to support decision-making. It often uses spreadsheets, SQL, dashboards, and charts."

    # Cloud Computing
    elif "cloud" in user_input or "cloud computing" in user_input or "aws" in user_input or "azure" in user_input:
        return "Cloud Computing focuses on using online services for storage, servers, databases, networking, and deployment. It is important for hosting scalable modern applications."

    # Cyber Security
    elif "cyber" in user_input or "cyber security" in user_input or "cybersecurity" in user_input or "security" in user_input or "hacking" in user_input:
        return "Cyber Security focuses on protecting systems, networks, and data from attacks. It includes security awareness, vulnerability analysis, ethical hacking basics, and network security."

    # DevOps
    elif "devops" in user_input or "dev ops" in user_input or "deployment" in user_input or "ci/cd" in user_input or "docker" in user_input:
        return "DevOps combines software development and IT operations. It focuses on automation, deployment, version control, CI/CD pipelines, containers, and monitoring."

    # Digital Marketing
    elif "digital marketing" in user_input or "marketing" in user_input or "seo" in user_input or "social media" in user_input:
        return "Digital Marketing focuses on promoting products and services online. It includes social media marketing, SEO, content marketing, email campaigns, analytics, and advertising strategies."

    # Beginner advice
    elif "beginner" in user_input or "start" in user_input or "first" in user_input or "recommend" in user_input or "which track" in user_input:
        return "For a complete beginner, Python Programming is a strong first choice. After that, you can move to Artificial Intelligence, Data Science, Backend Development, or Data Analytics."

    # Thanks
    elif "thank" in user_input or "thanks" in user_input:
        return f"You are welcome, {user_name}. Keep practicing step by step."

    # Fallback
    else:
        return "Sorry, I do not understand that question yet. Type 'help' to see what I can answer."


while True:
    user_input = input("You: ").lower().strip()

    if user_input == "":
        print("Bot: Please type something.")
        continue

    if user_input in exit_commands:
        print(f"Bot: Goodbye, {user_name}. Good luck with your DecodeLabs internship.")
        break

    if user_input == "help":
        show_help()
        continue

    response = get_response(user_input)
    print("Bot:", response)