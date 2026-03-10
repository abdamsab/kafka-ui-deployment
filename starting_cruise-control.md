# Starting Cruise Control with Docker Compose

## Two-Step Startup Process

Due to a circular dependency in the docker-compose-cc.yml setup, where Kafka brokers require Cruise Control JARs (populated in the shared volume by Cruise Control) but Cruise Control depends on Kafka being started, use the following two-step process:

1. Start Cruise Control first to populate the `cc-jars` volume with necessary JARs:

   ```
   docker-compose -f docker-compose-cc.yml up -d cruise-control
   ```

2. Once Cruise Control is running and the volume is populated, start the rest of the services:

   ```
   docker-compose -f docker-compose-cc.yml up -d
   ```

## Why Two-Step?

- **Circular Dependency Issue**: The `depends_on` in Cruise Control waits for Kafka to start, but Kafka cannot start without the metrics reporter JAR from the volume. The volume is only populated after Cruise Control starts, creating a deadlock.
- **Solution**: Starting Cruise Control alone first allows it to initialize and share the JARs via the volume. Then, Kafka can start with the JARs available, and Cruise Control can connect to the running cluster.
- **Note**: No need to remove `depends_on` from the YAML; the manual two-step commands override the dependency order.

This ensures all services start correctly without failures.