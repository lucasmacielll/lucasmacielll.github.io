"""Site content.

Everything the templates render lives here, so changing a project write-up
never means touching HTML.
"""

PROFILE = {
    "name": "Lucas Maciel",
    "role": "Solutions Analyst",
    "company": "Capgemini",
    "github": "lucasmacielll",
    "github_url": "https://github.com/lucasmacielll",
    "linkedin": "lucas-maciel-dev",
    "linkedin_url": "https://www.linkedin.com/in/lucas-maciel-dev",
    "intro": (
        "I'm a Solutions Analyst at Capgemini, moving into DevOps and site "
        "reliability engineering. Most of what's here is Azure infrastructure "
        "built end to end, authenticated with identity instead of passwords, "
        "and written up down to the parts that failed."
    ),
    "status": [
        ("Role", "Solutions Analyst, Capgemini"),
        ("Moving into", "DevOps &amp; SRE"),
        ("Aiming at", "Cloud Solution Architect"),
        ("Cloud", "Microsoft Azure"),
        ("Currently on", "Kubernetes, CI/CD, observability"),
    ],
}

TRACKS = [
    {
        "label": "Cloud",
        "title": "Architecture and administration",
        "body": (
            "Building and running Azure environments: identity, networking, data "
            "services, and the access model tying them together. If a connection "
            "string has a password in it, something went wrong earlier."
        ),
        "stack": ["Azure", "Entra ID", "Managed Identity", "Azure SQL", "Data Factory"],
    },
    {
        "label": "DevOps and SRE",
        "title": "Automate it, then watch it",
        "body": (
            "Pipelines, infrastructure as code, and the telemetry that tells you "
            "whether any of it works. You can't call something reliable if you "
            "can't measure it."
        ),
        "stack": [
            "Kubernetes", "Docker", "GitHub Actions", "Azure DevOps",
            "Terraform", "Ansible", "OpenTelemetry", "Grafana",
        ],
    },
    {
        "label": "AI and agents",
        "title": "Agents pointed at operations",
        "body": (
            "Using agents for the tedious half of ops work: reading errors, "
            "searching runbooks, parsing logs. Worth it when it shortens an "
            "incident."
        ),
        "stack": ["Azure AI Foundry", "Azure AI Agent Service", "Python", "AIOps"],
    },
]

PROJECTS = [
    {
        "slug": "kubernetes-troubleshooting-agent",
        "title": "Kubernetes troubleshooting agent",
        "date": "July 2026",
        "repo": "https://github.com/lucasmacielll/Foundry-Kubernetes-Troubleshotting-Agent",
        "repo_name": "Foundry-Kubernetes-Troubleshotting-Agent",
        "summary": (
            "An Azure AI Foundry agent that takes a Kubernetes error and works out "
            "what probably caused it."
        ),
        "stack": [
            "Azure AI Foundry", "Azure AI Agent Service", "GPT-5.1 Codex Mini",
            "Kubernetes", "Python", "Azure AI Search",
        ],
        "sections": [
            {
                "heading": "Why",
                "paragraphs": [
                    "The loop got old. A pod fails, you copy the error, you search it, "
                    "you land on a GitHub issue from four years ago, you try the top "
                    "answer. So I built something that does the searching part and "
                    "keeps the runbook in scope.",
                ],
            },
            {
                "heading": "How it's put together",
                "paragraphs": [
                    "The agent runs on Azure AI Foundry with GPT-5.1 Codex Mini behind "
                    "it. Its knowledge base is a Kubernetes runbook covering concepts, "
                    "common production incidents, kubectl commands, cluster "
                    "diagnostics, networking, storage, deployment failures and pod "
                    "lifecycle.",
                    "When the runbook doesn't cover something it falls back to web "
                    "search. Kubernetes docs, CNCF, Microsoft Learn, old GitHub issues. "
                    "The code interpreter handles anything that needs real parsing: "
                    "log output, YAML, resource calculations.",
                    "The system prompt is three lines. That was deliberate. The work "
                    "sits in the knowledge base, not in prompt wording.",
                ],
                "code": {
                    "caption": "System instructions",
                    "text": (
                        "You are a Kubernetes Expert.\n\n"
                        "When a user provides you with a Kubernetes error, you will\n"
                        "help them understand the error and provide suggested fixes."
                    ),
                },
            },
            {
                "heading": "What it answers well",
                "list": [
                    "CrashLoopBackOff and ImagePullBackOff",
                    "Pods stuck in Pending",
                    "Deployments that never become available",
                    "Failing readiness probes",
                    "CoreDNS debugging",
                    "Reading a kubectl output or a YAML you didn't write",
                ],
            },
            {
                "heading": "Not there yet",
                "paragraphs": [
                    "No Azure Monitor or Log Analytics integration, no AKS "
                    "diagnostics, no reading Prometheus metrics or Grafana "
                    "dashboards, single cluster only. That's roughly the order I "
                    "want to add them in.",
                    "The repository holds the documentation and implementation "
                    "guidance. Azure endpoints and credentials are kept out of it.",
                ],
            },
        ],
    },
    {
        "slug": "blob-to-azure-sql-etl",
        "title": "Blob Storage to Azure SQL, without a password",
        "date": "July 2026",
        "repo": "https://github.com/lucasmacielll/Azure-Data-Factory---Blob-Storage-to-Azure-SQL-Database-ETL-Pipeline",
        "repo_name": "Azure-Data-Factory---Blob-Storage-to-Azure-SQL-Database-ETL-Pipeline",
        "summary": (
            "A Data Factory pipeline moving CSV data into Azure SQL, authenticated "
            "end to end with Managed Identity and Entra ID."
        ),
        "stack": [
            "Azure Data Factory", "Blob Storage", "Azure SQL Database",
            "Microsoft Entra ID", "System Assigned Managed Identity",
        ],
        "sections": [
            {
                "heading": "The job",
                "paragraphs": [
                    "Read a CSV out of Blob Storage, run it through a Move and "
                    "Transform pipeline, land it in Azure SQL Database. That's the "
                    "whole description, and it took considerably longer than that "
                    "sentence suggests.",
                    "The pipeline wasn't really the point. Doing it with no stored "
                    "credential anywhere was. System Assigned Managed Identity on "
                    "the Data Factory, Entra ID doing the authentication, nothing "
                    "anywhere with a password in it.",
                ],
            },
            {
                "heading": "Four things that broke",
                "paragraphs": [
                    "I wrote all of them down, because that's the part I actually "
                    "learned from.",
                ],
                "numbered": [
                    "The SQL Server was set to Entra-only authentication while my "
                    "Linked Service was still configured for SQL auth. Switched the "
                    "Linked Service to System Assigned Managed Identity and dropped "
                    "SQL auth from the connection.",
                    "The Azure SQL firewall was blocking the Azure Integration "
                    "Runtime. Configured the firewall rules to allow Azure services "
                    "and re-validated connectivity.",
                    "Data Factory authenticated against Entra ID fine, then still "
                    "couldn't reach the database. The Managed Identity had no user "
                    "inside the database.",
                    "That fix failed at first because the Managed Identity's name "
                    "didn't match the Data Factory resource name. Found it in Entra "
                    "ID by Object ID, got the Enterprise Application name, then the "
                    "principal created cleanly.",
                ],
                "code": {
                    "caption": "Creating the database principal",
                    "text": (
                        "CREATE USER [ManagedIdentity] FROM EXTERNAL PROVIDER;\n\n"
                        "ALTER ROLE db_datareader ADD MEMBER [ManagedIdentity];\n"
                        "ALTER ROLE db_datawriter ADD MEMBER [ManagedIdentity];"
                    ),
                },
            },
            {
                "heading": "Worth saying",
                "paragraphs": [
                    "None of this is exotic. All of it costs you an afternoon if "
                    "nobody wrote it down, which is most of why the repository reads "
                    "the way it does.",
                ],
            },
        ],
    },
    {
        "slug": "git-study-notes",
        "title": "Git study notes",
        "date": "July 2026",
        "repo": "https://github.com/lucasmacielll/git-study-notes",
        "repo_name": "git-study-notes",
        "summary": (
            "Notes from working through Git properly instead of by muscle memory."
        ),
        "stack": ["Git", "GitHub Flow", "Conventional Commits"],
        "sections": [
            {
                "heading": "What's in it",
                "list": [
                    "Fundamentals",
                    "Branching",
                    "Remote repositories",
                    "Commit history",
                    "Advanced Git",
                    "Conventional Commits",
                    "GitHub Flow",
                ],
            },
            {
                "heading": "Why it's public",
                "paragraphs": [
                    "I write more carefully when someone might read it. That's the "
                    "entire reason. It's a study repository and it looks like one.",
                ],
            },
        ],
    },
]

EARLIER = [
    {
        "name": "Challenge-Fiap-2024",
        "url": "https://github.com/lucasmacielll/Challenge-Fiap-2024",
        "note": "Coursework at FIAP. A platform for buying automotive services "
                "online with the work completed in person.",
        "year": "2024",
    },
    {
        "name": "Tarefa-cap9",
        "url": "https://github.com/lucasmacielll/Tarefa-cap9",
        "note": "Coursework. HTML.",
        "year": "2024",
    },
]

NOW = [
    "Kubernetes administration, and observability treated as its own "
    "discipline. OpenTelemetry instrumentation, Grafana, and working out what "
    "actually belongs on a dashboard while something is on fire.",
    "Alongside that: Terraform and Ansible, and pipelines in Azure DevOps and "
    "GitHub Actions.",
    "There's a certification roadmap behind all of it, organised around the three "
    "tracks above. The exam is a checkpoint. Being able to run the thing under "
    "pressure is the goal.",
]
