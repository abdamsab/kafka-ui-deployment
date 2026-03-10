### To check container IP address:
```
docker inspect kafka-ui --format "{{.NetworkSettings.Networks.kafka_default.IPAddress}}"
```
Where `Kafka-1` is the name of the container.

## Create a Topics:
*PowerShell single command*
```
docker exec -it kafka-1 kafka-topics --create --topic freecodecamp-commit --bootstrap-server kafka-1:29092,kafka-2:29092,kafka-3:29092 --partitions 6 --replication-factor 2 --config retention.ms=604800000 --config compression.type=snappy

```
*Multiline command in powershell using backtick*
```
docker exec -it kafka-1 kafka-topics `
  --create `
  --topic freecodecamp-logs `
  --bootstrap-server kafka-1:29092,kafka-2:29092,kafka-3:29092 `
  --partitions 12 `
  --replication-factor 2 `
  --config retention.ms=604800000 `
  --config compression.type=snappy
```
*Switching to command Prompt from powershell*
```
cmd /c "docker exec -it kafka-1 kafka-topics --create --topic freecodecamp-views --bootstrap-server kafka-1:29092,kafka-2:29092,kafka-3:29092 --partitions 20 --replication-factor 2 --config retention.ms=604800000 --config compression.type=snappy"
```

### Verifying the Leader in Powershell

The command failed because grep and wc are Unix/Linux commands not available in PowerShell. Use PowerShell equivalents for text processing.

```
docker exec -it kafka-1 kafka-topics --describe --bootstrap-server kafka-1:29092,kafka-2:29092,kafka-3:29092 | Select-String "Leader: 1" | Measure-Object | Select-Object -ExpandProperty Count
```

- Select-String "Leader: 1" replaces grep to filter lines containing "Leader: 1".
- Measure-Object | Select-Object -ExpandProperty Count replaces wc -l to count the matching lines.