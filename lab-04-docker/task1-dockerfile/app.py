import yaml

data = yaml.safe_load("status: ok\napp: lab04\n")
print(f"Started {data['app']} with status={data['status']}")
