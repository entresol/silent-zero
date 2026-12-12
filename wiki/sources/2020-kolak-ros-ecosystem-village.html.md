# the ROS ecosystem

> The ROS 1 ecosystem: a few foundational working groups carry more than 80 per cent of dependencies while their membership grows little. measurement, full text.

Source · Kolak et al. 2020 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2020-kolak-ros-ecosystem-village.html

Sophia Kolak, Afsoon Afzal, Claire Le Goues, Michael Hilton and Christopher Steven Timperley (Columbia University, Carnegie Mellon University). "It Takes a Village to Build a Robot: An Empirical Study of The ROS Ecosystem", ICSME 2020 (venue from the pool; the copy read names none). Read in full. The data is on Zenodo (10.5281/zenodo.3997720).

## What it shows

- **Two layers of size.** The ROS 1 Kinetic distribution held 2,647 packages released in 11,866 versions by June 2019; on GitHub the authors found 230,488 ROS packages in 210,656 repositories (§III).
- **Growth.** Client packages on GitHub and their developers grew exponentially; the distribution grew linearly, like PyPI and Julia, though more slowly. Over 87,564 developers had contributed to client projects, against 8,538 to the distribution by May 2020 (§IV-A).
- **A few groups carry it.** The authors classify the organisations behind the distribution and name a small set of foundational working groups (core stacks and domain groups such as navigation, perception and drivers). They account for more than 80% of all dependencies, and 82% of ROS packages on GitHub rely only on their packages. Their membership "has grown little in recent years", while dependencies on them grow faster, which the authors say may matter for the ecosystem's long-term health (abstract, §I, §IV-C).
- **Loose dependencies.** Only 1.8% of dependencies in the distribution name a version; the installer takes the latest release (§II-A, §III-A).
- **Quality and use.** Citing Pichler et al., the authors note that a package's quality does not correlate with its use (§I); that study is not in the pool.

## How

Mining the `rosdistro` history of Kinetic (about 60,000 commits), the manifests of every released version and of every ROS package found on GitHub, plus a manual classification of 186 organisations (§III, §IV-B). Growth compared with PyPI and Julia via Libraries.io.

## Limits

A careful reader adds:

- **ROS 1 data.** The study covers Kinetic, the largest ROS 1 distribution, up to 2019 and 2020. ROS 2 has its own distributions and governance; the structure may have changed.
- **Dependency as a proxy.** Declared dependencies stand in for reuse and collaboration; copied code is not counted.
- **No quality measure of its own.** The paper measures structure. It does not say what share of packages is unmaintained or unsound.

## Against the wiki

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): the source for how the ecosystem is structured: a broad periphery on a narrow, slowly growing core.

## For Silent Zero

Our reading: what a robot builder relies on in ROS is mostly the small core the working groups maintain. A demonstration of ROS 2 on Silent Zero would therefore need that core: `rcl`, one middleware and a handful of packages. No `design/` page changes state.

## Related pages

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
