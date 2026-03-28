import csv
from dataclasses import dataclass, fields, astuple
import requests
from bs4 import BeautifulSoup, Tag

HOME_URL = "https://mate.academy/"

@dataclass
class Course:
    name: str
    short_description: str
    duration: str


COURSE_FIELDS = [field.name for field in fields(Course)]


def get_single_course(course: Tag) -> Course:
    return Course(
        name=course.select_one(".ProfessionCard_title__m7uno").text,
        short_description=course.select_one(".ProfessionCard_description__K8weo").text,
        duration=course.select_one(".ProfessionCard_duration__13PwX").text
    )


def get_all_courses() -> list[Course]:
    text = requests.get(HOME_URL).content
    soup = BeautifulSoup(text, "html.parser")
    courses = soup.select(".ProfessionCard_cardWrapper__BCg0O")
    return [get_single_course(course) for course in courses]


def write_course_to_csv(courses: [Course]) -> None:
    with open("results.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(COURSE_FIELDS)
        writer.writerows([astuple(course) for course in courses])


write_course_to_csv(get_all_courses())
