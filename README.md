# Kronuz C++ Libraries

**[Meet the Familiars](https://kronuz.com/cpp-libraries/)**: a short guide to finding
the library you need.

A growing set of small, standalone C++ building blocks, each in its own repository under
[github.com/Kronuz](https://github.com/Kronuz). This repo is the index: what exists, what
each one is for, and how to use them together. The collection spans text, containers,
concurrency, networking, storage, search, and the systems work underneath.

Each library gets its own README and tests. Some started inside larger systems; others
were written to solve a new problem directly. They belong here when they are useful on
their own.

There is no framework here. No umbrella header, no common runtime, no registration step.
Each library is one idea with a narrow surface, most are header-only, and you take the two
you need and ignore the rest.

## Using one

Every repo exposes a CMake target named `<name>::<name>` and pulls its own dependencies
through `FetchContent`, so linking one target puts the whole transitive header set on your
include path.

```cmake
include(FetchContent)
FetchContent_Declare(hashes
  GIT_REPOSITORY https://github.com/Kronuz/hashes.git
  GIT_TAG        main)
FetchContent_MakeAvailable(hashes)

target_link_libraries(my_app PRIVATE hashes::hashes)
```

C++20 is the norm, C++17 for a handful. Tests and demos only build when a repo is the
top-level project, so pulling a library in does not build its suite. `GIT_TAG main` tracks
the tip; pin a SHA when you need reproducibility. Before moving a pin past 2026-10-30, read
[docs/UPGRADING-2026-10.md](docs/UPGRADING-2026-10.md): for every library it lists what changes,
what the move buys and the commits not to pin, and
[Updating an application](docs/UPGRADING-2026-10.md#updating-an-application-for-agents) is the
step list for an agent that moves an application's pins. Everything is MIT licensed except
`btree` (Apache 2.0) and `static-string` (Boost 1.0, inherited from the [2017 Xapiand import](https://github.com/Kronuz/Xapiand/commit/085939b9fa7581256203bcf162ab27194cc66c31)). Some repos bundle third-party code under its own license:
`msgpack` (Boost 1.0 for msgpack-c), `snowball` (BSD 3-clause for the generated
stemmers), and `unicode` (the Unicode License for its tables).

The include filename often differs from the repo name: `char-classify` gives `chars.hh`,
`constexpr-phf` gives `phf.hh`, `enum-reflection` gives `enum.h`. [AGENTS.md](AGENTS.md)
lists the real include line for every one.

## Build status

Every library in the table below builds and runs its tests on Linux (x86_64 with GCC and Clang, arm64),
macOS (arm64, x86_64), and FreeBSD, plus an ASan and UBSan build, through the shared
workflow in [`.github/workflows/cmake.yml`](.github/workflows/cmake.yml).

Test checks stay active, including in fixtures that deliberately compare debug/release translation units. Compiler jobs enable standard-library hardening; ThreadSanitizer runs where the library has a concurrent API. Active repositories run nightly, dispatched from one place ([docs/nightly-ci.md](docs/nightly-ci.md)).
[`tools/preflight.sh`](tools/preflight.sh) runs the same matrix locally, on macOS and on
Linux and FreeBSD VMs, before a push. The other scripts in [`tools/`](tools/) compare benchmark
runs (`ab_compare.py`), check that every public header compiles alone (`selfcontained.sh`) and list
the first-party pins that are behind (`pins.sh`); [AGENTS.md](AGENTS.md#tools) describes them.

<table>
<tr>
<td><a href="https://github.com/Kronuz/allocators/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/allocators/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/allocators">allocators</a></td>
<td><a href="https://github.com/Kronuz/analysis/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/analysis/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/analysis">analysis</a></td>
<td><a href="https://github.com/Kronuz/atomic-shared-ptr/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/atomic-shared-ptr/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/atomic-shared-ptr">atomic-shared-ptr</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/automata/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/automata/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/automata">automata</a></td>
<td><a href="https://github.com/Kronuz/base-x/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/base-x/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/base-x">base-x</a></td>
<td><a href="https://github.com/Kronuz/bitpack/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/bitpack/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/bitpack">bitpack</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/bkd/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/bkd/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/bkd">bkd</a></td>
<td><a href="https://github.com/Kronuz/bloom-filter/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/bloom-filter/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/bloom-filter">bloom-filter</a></td>
<td><a href="https://github.com/Kronuz/boolean-parser/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/boolean-parser/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/boolean-parser">boolean-parser</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/btree/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/btree/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/btree">btree</a></td>
<td><a href="https://github.com/Kronuz/cartesian/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/cartesian/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/cartesian">cartesian</a></td>
<td><a href="https://github.com/Kronuz/char-classify/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/char-classify/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/char-classify">char-classify</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/completion/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/completion/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/completion">completion</a></td>
<td><a href="https://github.com/Kronuz/compressors/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/compressors/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/compressors">compressors</a></td>
<td><a href="https://github.com/Kronuz/consensus/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/consensus/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/consensus">consensus</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/constexpr-phf/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/constexpr-phf/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/constexpr-phf">constexpr-phf</a></td>
<td><a href="https://github.com/Kronuz/crc32c/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/crc32c/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/crc32c">crc32c</a></td>
<td><a href="https://github.com/Kronuz/ctrie/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/ctrie/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/ctrie">ctrie</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/cuuid/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/cuuid/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/cuuid">cuuid</a></td>
<td><a href="https://github.com/Kronuz/datetime/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/datetime/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/datetime">datetime</a></td>
<td><a href="https://github.com/Kronuz/docset/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/docset/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/docset">docset</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/double-metaphone/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/double-metaphone/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/double-metaphone">double-metaphone</a></td>
<td><a href="https://github.com/Kronuz/endian/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/endian/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/endian">endian</a></td>
<td><a href="https://github.com/Kronuz/enum-reflection/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/enum-reflection/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/enum-reflection">enum-reflection</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/epoch/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/epoch/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/epoch">epoch</a></td>
<td><a href="https://github.com/Kronuz/errno-names/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/errno-names/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/errno-names">errno-names</a></td>
<td><a href="https://github.com/Kronuz/escape/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/escape/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/escape">escape</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/faultlab/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/faultlab/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/faultlab">faultlab</a></td>
<td><a href="https://github.com/Kronuz/flat-map/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/flat-map/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/flat-map">flat-map</a></td>
<td><a href="https://github.com/Kronuz/flume/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/flume/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/flume">flume</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/fs/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/fs/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/fs">fs</a></td>
<td><a href="https://github.com/Kronuz/fst/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/fst/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/fst">fst</a></td>
<td><a href="https://github.com/Kronuz/fusefilter/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/fusefilter/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/fusefilter">fusefilter</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/generation-cache/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/generation-cache/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/generation-cache">generation-cache</a></td>
<td><a href="https://github.com/Kronuz/hashes/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/hashes/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/hashes">hashes</a></td>
<td><a href="https://github.com/Kronuz/htm/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/htm/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/htm">htm</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/http/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/http/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/http">http</a></td>
<td><a href="https://github.com/Kronuz/http-log/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/http-log/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/http-log">http-log</a></td>
<td><a href="https://github.com/Kronuz/http-parser/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/http-parser/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/http-parser">http-parser</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/io/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/io/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/io">io</a></td>
<td><a href="https://github.com/Kronuz/iterators/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/iterators/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/iterators">iterators</a></td>
<td><a href="https://github.com/Kronuz/journal/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/journal/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/journal">journal</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/lazy/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/lazy/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/lazy">lazy</a></td>
<td><a href="https://github.com/Kronuz/located-exception/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/located-exception/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/located-exception">located-exception</a></td>
<td><a href="https://github.com/Kronuz/logger/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/logger/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/logger">logger</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/lru-cache/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/lru-cache/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/lru-cache">lru-cache</a></td>
<td><a href="https://github.com/Kronuz/math/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/math/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/math">math</a></td>
<td><a href="https://github.com/Kronuz/md5/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/md5/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/md5">md5</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/metrics/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/metrics/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/metrics">metrics</a></td>
<td><a href="https://github.com/Kronuz/msgpack/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/msgpack/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/msgpack">msgpack</a></td>
<td><a href="https://github.com/Kronuz/namegen/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/namegen/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/namegen">namegen</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/nanosleep/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/nanosleep/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/nanosleep">nanosleep</a></td>
<td><a href="https://github.com/Kronuz/persistent-map/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/persistent-map/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/persistent-map">persistent-map</a></td>
<td><a href="https://github.com/Kronuz/pki/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/pki/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/pki">pki</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/prism/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/prism/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/prism">prism</a></td>
<td><a href="https://github.com/Kronuz/prospect/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/prospect/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/prospect">prospect</a></td>
<td><a href="https://github.com/Kronuz/queryparser/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/queryparser/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/queryparser">queryparser</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/queue/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/queue/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/queue">queue</a></td>
<td><a href="https://github.com/Kronuz/radix-router/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/radix-router/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/radix-router">radix-router</a></td>
<td><a href="https://github.com/Kronuz/random/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/random/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/random">random</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/reactor/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/reactor/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/reactor">reactor</a></td>
<td><a href="https://github.com/Kronuz/repr/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/repr/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/repr">repr</a></td>
<td><a href="https://github.com/Kronuz/residency/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/residency/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/residency">residency</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/scheduler/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/scheduler/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/scheduler">scheduler</a></td>
<td><a href="https://github.com/Kronuz/sha256/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/sha256/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/sha256">sha256</a></td>
<td><a href="https://github.com/Kronuz/snowball/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/snowball/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/snowball">snowball</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/sortable/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/sortable/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/sortable">sortable</a></td>
<td><a href="https://github.com/Kronuz/soundex/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/soundex/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/soundex">soundex</a></td>
<td><a href="https://github.com/Kronuz/split/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/split/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/split">split</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/stash/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/stash/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/stash">stash</a></td>
<td><a href="https://github.com/Kronuz/static-string/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/static-string/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/static-string">static-string</a></td>
<td><a href="https://github.com/Kronuz/storage/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/storage/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/storage">storage</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/strata/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/strata/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/strata">strata</a></td>
<td><a href="https://github.com/Kronuz/strict-stox/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/strict-stox/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/strict-stox">strict-stox</a></td>
<td><a href="https://github.com/Kronuz/string-similarity/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/string-similarity/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/string-similarity">string-similarity</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/stringified/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/stringified/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/stringified">stringified</a></td>
<td><a href="https://github.com/Kronuz/strings/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/strings/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/strings">strings</a></td>
<td><a href="https://github.com/Kronuz/system/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/system/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/system">system</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/task/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/task/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/task">task</a></td>
<td><a href="https://github.com/Kronuz/term-color/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/term-color/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/term-color">term-color</a></td>
<td><a href="https://github.com/Kronuz/termdict/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/termdict/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/termdict">termdict</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/time-point/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/time-point/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/time-point">time-point</a></td>
<td><a href="https://github.com/Kronuz/times/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/times/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/times">times</a></td>
<td><a href="https://github.com/Kronuz/traceback/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/traceback/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/traceback">traceback</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/uinteger_t/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/uinteger_t/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/uinteger_t">uinteger_t</a></td>
<td><a href="https://github.com/Kronuz/unicode/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/unicode/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/unicode">unicode</a></td>
<td><a href="https://github.com/Kronuz/url-parser/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/url-parser/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/url-parser">url-parser</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/utype/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/utype/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/utype">utype</a></td>
<td><a href="https://github.com/Kronuz/varint/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/varint/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/varint">varint</a></td>
<td><a href="https://github.com/Kronuz/wheel/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/wheel/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/wheel">wheel</a></td>
</tr>
<tr>
<td><a href="https://github.com/Kronuz/workpool/actions/workflows/ci.yml"><img src="https://github.com/Kronuz/workpool/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="https://github.com/Kronuz/workpool">workpool</a></td>
</tr>
</table>

Every active library must provide CI, real CTest cases and the supported platform/sanitizer matrix, following [AGENTS.md, Rules of engagement](AGENTS.md#rules-of-engagement). Pushes, pull requests, manual dispatch and nightly runs use the shared workflow; justified sanitizer exclusions are documented by the library. A local pass does not replace checking the hosted result.

The shared CMake workflow accepts `macos_llvm: true` for consumers that require standard-library features absent from the runner’s Apple toolchain. It installs Homebrew LLVM and selects its compiler and libc++; the default remains the Apple toolchain.

`server` is an archived libev prototype superseded architecturally by `reactor` and `http` (or `prism` for an assembled service). Its existing commits remain available; the successors are not drop-in CRTP API replacements.

`cluster` is archived: its volatile Raft is superseded by `consensus`, and nothing used its UDP-multicast `Bus` or `LivenessTracker`. Its existing commits remain available.

`btree` is the renamed `cpp-btree` repository. GitHub redirects the old repository and clone URLs, preserving the project and its stars. Keep the old name unused so the redirect survives. Header paths and the compatibility CMake alias remain available.

## What's here

**Foundations: bytes, strings, parsing.** `char-classify`, `static-string`, `strings`,
`split`, `repr`, `escape`, `stringified`, `strict-stox`, `utype`, `math`, `endian`,
`iterators`, `lazy`

**Compile time, hashing, identifiers, containers.** `constexpr-phf`, `ctrie`, `fst`, `termdict`, `automata`, `hashes`, `crc32c`,
`enum-reflection`, `uinteger_t`, `base-x`, `cuuid`, `md5`, `sha256`, `random`,
`bloom-filter`, `fusefilter`, `lru-cache`, `generation-cache`, `btree`, `flat-map`, `persistent-map`

**Concurrency, time, and the operating system.** `task`, `workpool`, `queue`, `stash`,
`scheduler`, `wheel`, `atomic-shared-ptr`, `allocators`, `nanosleep`, `epoch`, `time-point`,
`times`, `datetime`, `residency`, `io`, `fs`, `completion`

`allocators::resources` provides owning byte accounts, allocation adapters and explicit reservation bookkeeping without global allocation interception. Optional `allocators::retirement` supplies caller-owned deferred cleanup. Completion shares its allocation contexts, while Journal retains durable settlement policy around the shared reservation arithmetic.

**Networking, serialization, storage.** `reactor`, `http`, `http-parser`,
`http-log`, `radix-router`, `url-parser`, `compressors`, `varint`, `sortable`, `bitpack`, `docset`, `bkd`, `flume`, `storage`,
`msgpack`, `journal`, `consensus`, `prism`, `pki`

**Domain: geospatial, text, diagnostics.** `cartesian`, `htm`, `double-metaphone`,
`soundex`, `string-similarity`, `namegen`, `unicode`, `snowball`, `analysis`, `boolean-parser`, `queryparser`, `logger`, `term-color`, `traceback`,
`located-exception`, `errno-names`, `system`, `metrics`, `faultlab`

Dependencies run one way and stay shallow: more than half pull nothing first-party
at all. The service stack is the deepest chain,
`reactor` and `http-parser` under `http`, then `http-log`, then `prism`, and
[prism](https://github.com/Kronuz/prism) is the worked example of the whole thing
assembled into a running HTTP server.

## Full reference

[**AGENTS.md**](AGENTS.md) carries the detail: every library with its include line, CMake
target, dependencies, internal design, key API, a working example, and the cases where it
is the wrong tool. It also holds the rules for modifying one of these libraries, which
matter because several applications depend on them and most of those applications are not
in front of you.

It is written for coding agents, but it is the same reference a person wants.

How the libraries are measured and verified is in [docs/PERFORMANCE.md](docs/PERFORMANCE.md);
the dated surveys and audits, each with the status of its findings, are in
[docs/reviews/](docs/reviews/); what they taught is in [docs/LESSONS.md](docs/LESSONS.md).

## Background

The stories behind the libraries are the *Familiars* series on
[kronuz.com](https://kronuz.com/blog/session-zero/), alongside the story of the
search engine they came out of; each library with a post links it from its README.

`flat-map` provides `kronuz::flat_map`, a C++20 sorted-vector map, plus a bulk builder and linear merge traversal. Include `flat_map.hh` and link `flat_map::flat_map`; it has no external dependencies. Value moves must not throw, keys remain mutable, and mutation invalidates borrowed entries. Use bulk construction and `erase_if` to avoid repeated shifts. Integer keys under the default ordering search with a branchless lower bound, and trivially copyable entries shift with one `memmove` (`bench/bench.cc`).

`persistent-map` provides `persistent_map::PersistentMap`, a C++20 immutable AVL map with shared historical roots, stored comparator and allocator policies, and owner-driven node collection. Include `persistent_map.h` and link `persistent_map::persistent_map`; it has no dependencies. All access and ownership changes use one serialized executor. Collection budgets count nodes; final arena release can reclaim the remaining graph synchronously.
