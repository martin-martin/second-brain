# Module Dependency Graph

Internal import relationships for `second_brain`.

```mermaid
flowchart LR
    subgraph Entry
        main["__main__"]
    end

    subgraph Core
        cli["cli"]
    end

    subgraph Services
        app["app"]
        notes["notes"]
    end

    main --> cli
    cli --> app
    cli --> notes
```

No circular dependencies detected.
