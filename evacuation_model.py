import mesa
import numpy as np
import matplotlib.pyplot as plt


# Individual person in the room
class Person(mesa.Agent):

    def __init__(self, model, x, y):
        super().__init__(model)

        self.x = x
        self.y = y
        self.speed = self.random.uniform(0.12, 0.20)
        self.evacuated = False

    def step(self):

        if self.evacuated:
            return

        # Find the nearest point along the exit
        exit_y = np.clip(self.y, 7.5, 12.5)

        # Direction toward the exit
        dx = 20 - self.x
        dy = exit_y - self.y

        distance = np.sqrt(dx**2 + dy**2)

        if distance > 0:
            dx /= distance
            dy /= distance

        # Basic personal-space behavior
        for other in self.model.people:

            if other is self or other.evacuated:
                continue

            distance = np.sqrt(
                (self.x - other.x)**2 +
                (self.y - other.y)**2
            )

            if 0 < distance < self.model.personal_space:
                dx += 0.3 * (self.x - other.x) / distance
                dy += 0.3 * (self.y - other.y) / distance

        # Normalize movement
        magnitude = np.sqrt(dx**2 + dy**2)

        if magnitude > 0:
            dx /= magnitude
            dy /= magnitude

        # Move toward the exit
        self.x += dx * self.speed
        self.y += dy * self.speed

        # Keep agents inside the room unless they reach the exit
        self.y = np.clip(self.y, 0, 20)

        # Check whether the person has evacuated
        if self.x >= 20 and 7.5 <= self.y <= 12.5:
            self.evacuated = True
            self.model.evacuated_count += 1
        else:
            self.x = min(self.x, 19.9)


# Overall evacuation model
class EvacuationModel(mesa.Model):

    def __init__(self, num_people=100,
                 personal_space=0.6):

        super().__init__()

        self.personal_space = personal_space
        self.evacuated_count = 0

        self.people = []

        # Randomly place people in the room
        for i in range(num_people):

            x = self.random.uniform(0, 18)
            y = self.random.uniform(0, 20)

            person = Person(self, x, y)
            self.people.append(person)

    def step(self):

        # Update every agent
        self.agents.do("step")


# Run the simulation
model = EvacuationModel(
    num_people=100,
    personal_space=0.6
)

steps = 0

while model.evacuated_count < 100 and steps < 2000:

    model.step()
    steps += 1

    remaining = 100 - model.evacuated_count

    print(
        "Step:", steps,
        "People remaining:", remaining
    )


print("Total evacuation steps:", steps)
print("People evacuated:", model.evacuated_count)


# Basic visualization
for person in model.people:

    if not person.evacuated:
        plt.scatter(person.x, person.y, color="blue")

plt.xlim(0, 21)
plt.ylim(0, 20)

plt.axvline(20, ymin=0.375, ymax=0.625,
            color="green", linewidth=5,
            label="Exit")

plt.title("Basic Crowd Evacuation Model")
plt.xlabel("Room Width (m)")
plt.ylabel("Room Height (m)")
plt.legend()
plt.show()
