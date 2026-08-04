from app.services.policy_service import PolicyService

service = PolicyService()

print("=" * 50)
print(service.get_policy()[:500])

print("=" * 50)

results = service.search_policy("return")

for line in results:
    print(line)