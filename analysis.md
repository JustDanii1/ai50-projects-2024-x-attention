# Analysis

## Layer 5, Head 6

This attention head appears to capture the relationship between prepositions, determiners, and adjectives and the head noun of the noun phrase they introduce or modify (represented here by the [MASK] token). In the diagrams, tokens such as "into", "under", "the", and "old" attend strongly to the [MASK] token.

Example Sentences:
- The cat slept under the old wooden [MASK].
- He walked into the big empty [MASK].

## Layer 9, Head 11

This attention head appears to learn coreference resolution between possessive pronouns and their antecedents: possessive pronouns (such as "his" and "her") attend strongly to the nouns they refer to, even when other words (such as adverbs and verbs) appear in between.

Example Sentences:
- John carefully washed his [MASK].
- Mary quickly lost her [MASK].