class VacuumReflexAgent:
    def __init__(self):
        self.environment = {'A': 'Dirty', 'B': 'Dirty'}
        self.location = 'A'

    def perceive_and_act(self):
        steps = 0
        while 'Dirty' in self.environment.values():
            steps += 1
            status = self.environment[self.location]
            print(f"Step {steps}: Location {self.location} is {status}.")
            
            if status == 'Dirty':
                print(f"  -> Action: Suck dirt at {self.location}")
                self.environment[self.location] = 'Clean'
            elif self.location == 'A':
                print("  -> Action: Move Right to B")
                self.location = 'B'
            elif self.location == 'B':
                print("  -> Action: Move Left to A")
                self.location = 'A'
        print("Environment is completely clean!")

agent = VacuumReflexAgent()
agent.perceive_and_act()
