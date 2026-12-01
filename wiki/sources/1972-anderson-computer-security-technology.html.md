# Anderson: Computer Security Technology Planning Study, Vol. II (1972)

> The reference monitor and its three conditions, from the Air Force’s planning study. design, sections on the monitor and the plan.

Source · LLM reviewed · updated 2026-12-01 · https://silentzero.ooo/wiki/sources/1972-anderson-computer-security-technology.html

Report ESD-TR-73-51 (the scan is stamped October 1972), prepared for the U.S. Air Force Electronic Systems Division by James P. Anderson & Co. Volume II of the study; the paper cites it as Anderson 1972. Read in part: the sections that define the reference monitor and the development plan (§3.3 to §3.6, §4.1) and the certification passage (§7.5). The report runs to several hundred pages of text on Air Force computing, threats, costs and plans; the rest was not read, and no claim on this page rests on it. The scan is optical character recognition with errors.

## What it shows

- **The reference monitor.** The study defines a reference monitor that validates every reference a program in execution makes, to programs, data and peripherals, against what is authorized for the user, including the kind of access, such as read or read and write (§3.4). Its implementation is the reference validation mechanism, "a combination of hardware and software".
- **Three principles.** The mechanism must be tamper proof, must always be invoked, and "must be small enough to be subject to analysis and tests to assure that it is correct" (§3.4). The report explains the third as being "capable of being proved to be correct". §4.1.1 restates it as small enough "to be tested (exhaustively if necessary)".
- **Always invoked means for the operating system too.** The report says continuous invocation applies to all programs, including the operating system itself (§3.4), and requires that the supervisor acting for a user is limited to that user's reference capability (§3.3).
- **Why small matters.** If the security controls are gathered in one hopefully small part of the operating system and that part is correct and unalterable, the rest of the system and the user programs matter only for the access they are authorized to have (§4.1.1). Because of this centralisation, the certification passage says, the whole operating system need not be certified (§7.5).
- **Origin of the idea.** The report says the concept and its operating principles derive from the work of Lampson, Graham and Denning "and others" on capability models, and calls them the most viable approach to certifiable secure systems (§4.1.1, end).
- **Hardware.** The report says a descriptor architecture has the characteristics for an efficient mechanism, names the Hewlett-Packard 3000 and the Honeywell 6180 (Multics) as machines that "appear initially attractive" as a base, and says it does not claim descriptor machines are intrinsically secure (§3.5).

## How

A planning study by a panel for a funding agency. It reasons from the Air Force's problems and from attacks on existing systems to a development plan. It reports no implementation, test or proof.

## Limits

The authors call the claim a hypothesis: a system secure against an internal malicious programmer "can result from" employing a reference monitor (§4.1.1). The threat they treat is a malicious user who finds a design or implementation flaw. The study predates both formal verification of kernels and agents. A careful reader adds that the three conditions were requirements to be met by a future design, and the report does not show that any system met them.

## Against the wiki

- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md): **creates** the page.
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md): **extends** as history. A verified kernel is one answer to the third condition; the report asks for a mechanism small enough to be proved correct. Our reading.
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md): **extends**. Our reading: Anderson requires that the operating system acting for a user holds only that user's reference capability. this is the worry of Hardy's later example; the report does not use the term.

## For Silent Zero

The paper (Section 1) cites the three conditions and takes the size of the trusted part from the third. Confirmed: the report states them, and "analysed and tested" matches §3.4. The paper does not mention that §4.1.1 words the third as testable exhaustively, a stronger wording than "analysed and tested". No design page changes state; [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md) gains a line on the paper's use of this source.

## Related pages

- [The kernel](https://silentzero.ooo/wiki/design/kernel.html.md)
- [Confused deputy](https://silentzero.ooo/wiki/concepts/confused-deputy.html.md)
- [Reference monitor](https://silentzero.ooo/wiki/concepts/reference-monitor.html.md)
- [seL4](https://silentzero.ooo/wiki/systems/sel4.html.md)
