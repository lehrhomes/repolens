# ADR 0002: Tree-sitter for parsing, explicit confidence for every relationship

- Status: accepted
- Date: 2026-12-13

## Context
Tree-sitter gives fast, error-tolerant syntax trees for many languages, but no type information.
Calls like `obj.save()` cannot always be resolved to one definition. Full type checkers
(pyright, tsc) would be more precise but are heavy, slow on large repos and language-specific.

## Decision
Use tree-sitter for all languages. Resolve what can be resolved statically and label every edge
with `certain`, `likely` or `possible`. Never present a guess as a fact.

## Consequences
- Same pipeline for all languages, works on broken/incomplete code.
- Function-level call graphs are partly heuristic; the UI and docs must say so.
- A type-checker-based "precise mode" can be added later per language.
