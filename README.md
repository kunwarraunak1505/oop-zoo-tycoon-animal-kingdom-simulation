```markdown
# OOP Zoo Tycoon: Animal Kingdom Simulation

**Overview:**

This project is a Python-based simulation of a zoo, designed to demonstrate the principles of Object-Oriented Programming (OOP).  It models various animal species as classes, each with unique attributes (diet, habitat, etc.) and methods (feeding, interacting with visitors). The simulation manages the animals' needs, tracks their health, and simulates interactions within their respective exhibits.  This project serves as a practical example of OOP concepts like inheritance, polymorphism, and encapsulation.


**How to Run:**

1. **Install Dependencies:**  Ensure you have Python 3 installed.  Then, install the required packages listed in `requirements.txt` using pip:

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Simulation:** Execute the main script:

   ```bash
   python main.py
   ```

**Example Output:**

The simulation will output text-based updates to the console, detailing events such as animal feeding schedules, visitor interactions, animal births, and animal health statuses.  For example, you might see output like:

```
Feeding time!  Lion Simba consumed 10kg of meat.
Visitor interaction: Giraffe Gertrude received a petting.
Newborn Zebra born to parents Zola and Zack!
Panda Po's health is currently 85%.
```

The specific output will vary depending on the simulation's random events and the actions of the simulated animals.


**Project Structure:**

* `main.py`: The main program file that runs the zoo simulation.
* `animals/`: Directory containing Python files for different animal classes (e.g., `lion.py`, `zebra.py`).
* `enclosure/`: Directory containing Python files related to zoo enclosures and habitats.
* `requirements.txt`: Lists the project's dependencies.


**Contributing:**

Contributions are welcome! Please open an issue to discuss any potential improvements or bug fixes before submitting a pull request.


**License:**

[Specify your license here, e.g., MIT License]
```