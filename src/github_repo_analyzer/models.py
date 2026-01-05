from dataclasses import dataclass

@dataclass
class Repository:
    name: str
    stars: int
    forks: int
    open_issues: int

@dataclass
class Contributor:
    username: str
    contributions: int

