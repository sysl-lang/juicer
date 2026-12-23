# Grammars

`squiggly.tmLanguage.json` is juicer's own, for [squiggly](https://github.com/sysl-lang/squiggly)
templates: the tags are its own, and the HTML around them is coloured by the HTML grammar.

Every other language juicer colours without a site's help is one the
[highlighter](https://github.com/sysl-lang/highlighter) package carries. Its `THIRD-PARTY-NOTICES.txt`
holds each grammar's copyright line and licence, which a copy of juicer owes. It carries permissively
licensed grammars only, so Java's and HashiCorp's for HCL and Terraform are not there; a site can add
them in its own `grammars/` directory.
