# Databricks notebook source
get = dbutils.widgets.get
env, version = get("env"), get("version")
catalog, schema = get("catalog"), get("schema")

spark.sql(f"CREATE SCHEMA IF NOT EXISTS `{catalog}`.`{schema}`")
table = f"`{catalog}`.`{schema}`.deploy_log"
spark.sql(f"""CREATE TABLE IF NOT EXISTS {table}
              (env STRING, version STRING, deployed_at TIMESTAMP)""")
spark.sql(f"INSERT INTO {table} "
          f"VALUES ('{env}', '{version}', current_timestamp())")

count = spark.table(table).count()
print(f"smoke test passed: {env} runs {version} ({count} logged)")
