from pyscript import document

class Classmate:
    def __init__(self, name, sec, sub):
        self.name = name
        self.sec = sec
        self.sub = sub

    def introduce(self):
        return f"{self.name} | {self.sec} | {self.sub}"
    
classmates = [
    Classmate("Michael Balagat", "Sapphire", "English"),
    Classmate("Miko Bernardo", "Sapphire", "Math"),
    Classmate("Carriena Caguiron", "Sapphire", "Social Studies"),
    Classmate("Lorenzo Calida", "Sapphire", "Science"),
    Classmate("Jazmar Chan", "Sapphire", "Physical Education"),
]

list_visible = False
# Initially hide the list container
def render_list():
    body = document.getElementById("listBody")
    body.innerHTML = ""

    for c in classmates:
        row = document.createElement("tr")

        name_cell = document.createElement("td")
        name_cell.textContent = c.name

        section_cell = document.createElement("td")
        section_cell.textContent = c.sec

        subject_cell = document.createElement("td")
        subject_cell.textContent = c.sub

        row.appendChild(name_cell)
        row.appendChild(section_cell)
        row.appendChild(subject_cell)

        body.appendChild(row)

def add_classmate(e):
    name = document.getElementById("nameInput").value.strip()
    section = document.getElementById("sectionInput").value.strip()
    subject = document.getElementById("subjectInput").value.strip()

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))

        document.getElementById("nameInput").value = ""
        document.getElementById("sectionInput").value = ""
        document.getElementById("subjectInput").value = ""

        if list_visible:
            render_list()

def toggle_list(e):
    global list_visible

    container = document.getElementById("listContainer")
    button = document.getElementById("toggleBtn")

    if list_visible:
        container.style.display = "none"
        button.textContent = "Show Classmates"
        list_visible = False
    else:
        render_list()
        container.style.display = "table"
        button.textContent = "Hide Classmates"
        list_visible = True