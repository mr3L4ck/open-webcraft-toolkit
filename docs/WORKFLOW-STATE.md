# Local Workflow State

The workflow runner stores progress under \`.owct/active-workflow.json\` by default. This directory is excluded from Git. Do not commit workflow state or reports containing private project context. The JSON file records task description, skill IDs, approval scope, status, hand-offs, and event history. Protect it as project data.
