```mermaid
graph TD
    A[User Interface] --> B[Resume Review Agent]
    A --> C[Job Matching Agent]
    A --> D[Interview Simulation Agent]
    B --> E[A2A Protocol]
    C --> E
    D --> E
    E --> F[Memory Manager]
    E --> G[Observability System]
```