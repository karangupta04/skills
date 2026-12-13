# My skills

Personal skills live here, one folder per skill, each with a `SKILL.md`.

## Add a skill

1. Copy the template: `cp -r template my-skills/<skill-name>` (from the repo root)
2. Fill in the `name` and `description` frontmatter and the instructions.
   (Or ask Claude to use the `skill-creator` skill to draft and test it.)
3. Add the path to the `my-skills` plugin in `.claude-plugin/marketplace.json`
   (create that plugin entry with the first skill):

```json
{
  "name": "my-skills",
  "description": "Karan's personal skills",
  "source": "./",
  "strict": false,
  "skills": ["./my-skills/<skill-name>"]
}
```

4. Commit and push, then in Claude Code: `/plugin marketplace update karan-skills`.

This repo is public: never put secrets, customer data or employer-confidential
material in a skill.
