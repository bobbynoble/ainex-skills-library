from pathlib import Path
import json
root=Path(__file__).parent.parent
text=(root/'SKILL.md').read_text(encoding='utf-8')
assert text.startswith('---\n') and 'name: ainex-healthcare-integration-mcp' in text
for f in ['templates/intake.json','references/tool-design-standard.md','references/security-controls.md','references/test-catalogue.md','scripts/build_mcp_assessment.py','scripts/validate_generated.py']:
    assert (root/f).exists(), f'Missing {f}'
json.loads((root/'templates/intake.json').read_text(encoding='utf-8'))
print('Skill package validation passed')
