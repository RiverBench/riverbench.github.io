{{ top_buttons() }}

# Dataset compatibility notes
<!-- Note: this specific title (Dataset compatibility notes) is used in the RiverBench metadata ontology to point users here. If you rename this page, update the ontology. -->

RiverBench uses the [RDF 1.1 specification](https://www.w3.org/TR/rdf11-concepts/) as its compatibility basis. However, life is never that simple. This page explains the various quirks in RDF 1.1 support across different systems, as well as its extensions and non-standard features.

## ASCII control characters and RDF/XML

RDF 1.1 allows any valid Unicode string to be used as the lexical value of an RDF literal ([see the spec](https://www.w3.org/TR/rdf11-concepts/#section-Graph-Literal)). This notably includes all ASCII characters from `0x00` to `0x1F`, which are commonly referred to as ASCII control characters.

A few of these characters are troublesome for some RDF systems. The most notable example of this is the [RDF/XML 1.1 serialization format](https://www.w3.org/TR/rdf-syntax-grammar/) which uses [XML 1.0](https://www.w3.org/TR/xml/) as its basis. XML 1.0 disallows using certain ASCII control characters in XML documents, and at the same time it also disallows using the `&#xHH;` escape sequences for these characters. This means that XML 1.0 and, in turn, RDF/XML 1.1 cannot represent these characters *at all*.

So, the following characters cannot be encoded in RDF/XML 1.1:

- `0x00`-`0x08`
- `0x0B`
- `0x0C`
- `0x0E`-`0x1F`

It should be stressed here that literals using these characters are completely valid according to RDF 1.1, and there are real-life use cases where these characters may occur. For example, in datasets with web-scraped data, such as [`politiquices`](../datasets/politiquices/index.md), [`nanopubs`](../datasets/nanopubs/index.md), or [`openaire-lod`](../datasets/openaire-lod/index.md), such "ugly" strings are common.

As the issue concerns only one serialization format (and a "legacy" one at that), RiverBench took the decision to keep these characters as-is in its datasets, to accurately represent the original data. This means that some datasets may not be fully representable in RDF/XML 1.1. Instead, RiverBench computes the number of such characters in the dataset and publishes this information in dataset metadata and documentation.

In the [metadata](metadata.md), the `#!turtle rb:AsciiControlCharacterCountStatistics` class is used to represent the number of ASCII control characters in the dataset. This count includes only the characters problematic for RDF/XML 1.1, as indicated above. These statistics are also displayed on the dataset pages (example from [`politiquices`](../datasets/politiquices/index.md)):

![ASCII control character statistics](../assets/ascii_control_char_stats.png)

### RDF/XML 1.2

[RDF/XML 1.2](https://www.w3.org/TR/rdf12-xml/) will upgrade to [XML 1.1](https://www.w3.org/TR/xml11), which added support for escaping the aforementioned characters, except for `0x00`. This means that RDF/XML 1.2 will still technically not be able to represent all RDF literals, but at least the range of incompatible characters will be much smaller.

## RDF 1.2

RiverBench also includes datasets that use [RDF 1.2](https://www.w3.org/TR/rdf12-concepts/) triple terms. RDF 1.2 is not a final W3C Recommendation yet, so some details may still change. Datasets using triple terms are marked as such in the metadata and documentation, and are present only in `*-rdf12` benchmark profiles. These profiles also include all matching RDF 1.1 datasets, because RDF 1.2 is a superset of RDF 1.1.

Before version 3.0.0, RiverBench used [RDF-star](https://www.w3.org/2021/12/rdf-star.html) instead, and the profiles were named `*-rdfstar`. RDF 1.2 is not fully compatible with RDF-star: triple terms can only be used in the object position. Quoted triples in the subject position were converted to [reifiers](https://www.w3.org/TR/rdf12-concepts/#section-triple-terms-reification), which means that the converted datasets have more statements than before. For example:

```turtle
# RDF-star
<< :s :p :o >> :since 2009 .

# RDF 1.2
_:r rdf:reifies <<( :s :p :o )>> .
_:r :since 2009 .
```

## Other non-standard RDF features

RiverBench welcomes datasets that extend RDF 1.1 in other ways, such as using generalized triples, or introducing something entirely new. In that case, such a dataset will be appropriately marked and placed in a separate `nonstandard` benchmark profile. When [submitting your dataset](creating-new-dataset.md), you will have the option to point out any non-standard features of your dataset.

## Package stability guarantees

See the page on the [dataset release formats](dataset-release-format.md#package-stability-guarantees) for information on what kind of guarantees RiverBench provides for the stability of the dataset packages.

## See also

- [Dataset release format](dataset-release-format.md)
- [Using RiverBench in practice](using.md)
