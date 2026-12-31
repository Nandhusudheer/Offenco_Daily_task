services = [("auth", "prod", "v1.4"), ("billing", "prod", "v1.2"), ("notify", "prod",
"v1.0")]
updated = []
for service_name, environment, version in services:
    updated.append((service_name , environment ,"v2.0"))
print(updated)