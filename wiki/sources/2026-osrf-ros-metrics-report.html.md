# the 2025 ROS metrics report

> The project’s own 2025 figures: 984 million package downloads, 1.3 million unique IPs in October 2025, ROS 2 at 91.2 per cent. report, announcement only.

Source · OSRF 2026 · LLM reviewed · updated 2026-12-11 · https://silentzero.ooo/wiki/sources/2026-osrf-ros-metrics-report.html

Open Source Robotics Foundation. "2025 ROS Metrics Report", announced on the ROS Discourse on 19 February 2026. Read: the announcement with its summary of highlights. The full report (a PDF of 3.7 MB) was not read.

## What it shows

All figures are the project's own, as the announcement states them.

- **Downloads.** 984,135,185 ROS package downloads in 2025, 85.18% more than in 2024, although data for July is missing.
- **Users, by proxy.** Over 1,300,000 unique IP addresses downloaded ROS packages in October 2025 (1,315,867, against 843,959 in October 2024).
- **ROS 2 has taken over.** ROS 2 made up 91.2% of downloads in October 2025; Humble makes up 48.53% and Jazzy 24.45%, "currently" by the announcement. ROS 1 downloads fell by slightly over 5% from October 2024 to October 2025; the ROS Wiki, ROS 1's documentation, is at end of life.
- **Packages and contributors.** 34,614 unique ROS packages available through apt (up 9.15%); 3,848 GitHub repositories tagged "ROS2" (up 39%) and 8,744 tagged "ROS". The ROS 2 GitHub organisation saw 11.2% more contributors and 37.59% more pull requests.
- **Community.** Discourse topics up 40% to 1,472 a year, posts up 24% to 4,901; questions on Robotics Stack Exchange down 42.49%, which the report attributes to developers asking language models instead.

## How

Aggregate statistics from the project's servers, GitHub and web analytics. The announcement says the project does not track users.

## Limits

The announcement says the data "don't always capture the information we would like". A careful reader adds:

- **Downloads are not users.** One machine pulls many packages; container builds and CI pull them again. Unique IPs both over- and undercount people.
- **The project measures itself.** No independent figure for industrial use is given. The announcement gives no count of robots in production; its only industry figure is the project's private list of ROS companies, up 26% to 1,579.
- **Partial read.** The full report may qualify these highlights.

## Against the wiki

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md): the page's figures on adoption and on the shift from ROS 1 to ROS 2.

## For Silent Zero

Our reading: by its own count ROS is large and still growing, and almost all of it is now ROS 2. A showcase that speaks to robot builders therefore means ROS 2. The figures say nothing about safety-critical use. No `design/` page changes state.

## Related pages

- [ROS and ROS 2](https://silentzero.ooo/wiki/systems/ros.html.md)
