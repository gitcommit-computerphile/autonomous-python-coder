from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class AssignmentCoder():
    """Single-agent crew that writes and executes Python code safely."""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def python_coder(self) -> Agent:
        return Agent(
            config=self.agents_config['python_coder'],
            allow_code_execution=True,
            code_execution_mode="safe",  # runs code inside Docker container
            verbose=True,
        )

    @task
    def solve_coding_assignment(self) -> Task:
        return Task(
            config=self.tasks_config['solve_coding_assignment'],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )