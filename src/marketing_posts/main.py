#!/usr/bin/env python
import os
from datetime import date

from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)

import sys
from marketing_posts.crew import MarketingPostsCrew


def run():
    # Replace with your inputs, it will automatically interpolate any tasks and agents information
    inputs = {
        "research_year": date.today().year,
        'customer_domain': 'crewai.com',
        'project_description': """
CrewAI, a leading provider of multi-agent systems, aims to revolutionize marketing automation for its enterprise clients. This project involves developing an innovative marketing strategy to showcase CrewAI's advanced AI-driven solutions, emphasizing ease of use, scalability, and integration capabilities. The campaign will target tech-savvy decision-makers in medium to large enterprises, highlighting success stories and the transformative potential of CrewAI's platform.

Customer Domain: AI and Automation Solutions
Project Overview: Creating a comprehensive marketing campaign to boost awareness and adoption of CrewAI's services among enterprise clients.
"""
    }
    # MarketingPostsCrew().crew().kickoff(inputs=inputs)
    result = MarketingPostsCrew().crew().kickoff(inputs=inputs)

    headings = [
        "市场与竞品调研",
        "项目与目标受众分析",
        "营销策略",
        "营销活动创意",
        "最终营销文案",
    ]
    sections = ["# 营销策划报告"]

    for heading, task_output in zip(headings, result.tasks_output):
        sections.append(f"## {heading}")

        if task_output.json_dict:
            for field, value in task_output.json_dict.items():
                sections.append(f"### {field}")
                if isinstance(value, list):
                    sections.append("\n".join(f"- {item}" for item in value))
                else:
                    sections.append(str(value))
        else:
            sections.append(task_output.raw.strip())

    model_name = os.environ["QWEN_MODEL"].split("/")[-1]
    output_path = Path(__file__).resolve().parents[2] / f"marketing_result_{model_name}.md"
    output_path.write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    print(f"报告已保存到 {output_path}")



def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "research_year": date.today().year,
        'customer_domain': 'crewai.com',
        'project_description': """
CrewAI, a leading provider of multi-agent systems, aims to revolutionize marketing automation for its enterprise clients. This project involves developing an innovative marketing strategy to showcase CrewAI's advanced AI-driven solutions, emphasizing ease of use, scalability, and integration capabilities. The campaign will target tech-savvy decision-makers in medium to large enterprises, highlighting success stories and the transformative potential of CrewAI's platform.

Customer Domain: AI and Automation Solutions
Project Overview: Creating a comprehensive marketing campaign to boost awareness and adoption of CrewAI's services among enterprise clients.
"""
    }
    try:
        MarketingPostsCrew().crew().train(n_iterations=int(sys.argv[1]), inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

if __name__ == "__main__":
    run()
