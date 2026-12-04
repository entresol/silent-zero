# Android permissions, user attention, comprehension and behavior

> 17 % of Android users paid attention to install-time permissions, 3 % of survey respondents answered all three comprehension questions; abstract page only. survey, partial.

Source · Felt et al. 2012 · LLM reviewed · updated 2026-12-04 · https://silentzero.ooo/wiki/sources/2012-felt-android-permissions-user.html

Adrienne Porter Felt, Elizabeth Ha, Serge Egelman, Ariel Haney, Erika Chin and David Wagner. "Android Permissions: User Attention, Comprehension, and Behavior", Technical Report UCB/EECS-2012-26, EECS Department, University of California, Berkeley, 17 February 2012. [Report page](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2012/EECS-2012-26.html).

**Read in part.** This page rests on the report's abstract page on the department's site, which gives the abstract and the citation data. The report's body (method, questions, tables, recommendations) was not read, so every claim below is the abstract's claim and nothing more. That is why the page stays `drafted`.

## What it shows

- **The question.** Android's permission system is meant to inform users about the risks of installing an application: at installation the user can review the permission requests and cancel if they are excessive or objectionable. The authors ask whether this warns users effectively, that is, whether users pay attention to permission information, understand it and act on it during installation (abstract).
- **Attention.** Both the Internet survey and the laboratory study found that 17 per cent of people paid attention to permissions during installation (abstract).
- **Comprehension.** Only 3 per cent of the Internet survey's respondents answered all three permission comprehension questions correctly (abstract).
- **The authors' conclusion.** Current Android permission warnings "do not help most users make correct security decisions" (abstract).
- **A minority.** "A notable minority" of users showed both awareness of the warnings and reasonable rates of comprehension (abstract).
- **Recommendations.** The report presents recommendations for improving attention and comprehension and names open challenges. The abstract page does not say what they are.

## How

Two usability studies, according to the abstract: an Internet survey of 308 Android users and a laboratory study in which 25 Android users were interviewed and observed. The abstract gives no more about recruitment, the questions or the applications used.

## Limits

What the authors say, in the abstract: the findings concern permission warnings as they were in 2012 ("current" then). The figures come from two samples of 308 and 25 people.

A careful reader adds, marked as our reading and not from the source:

- The abstract does not say how the samples were drawn, how "paid attention" was measured, or what the three comprehension questions were. A figure such as 17 per cent cannot be judged without them, and the body would have to be read for that.
- The abstract gives the 17 per cent for both studies together and the 3 per cent for the survey only. It says nothing about comprehension in the laboratory study.
- The study is of a consent dialog shown once at installation, in an operating system of 2012. Android has changed since; this page makes no claim about later versions.

## Against the wiki

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md): **extends**. The page already lists approval fatigue as an open question, citing CaMeL's measured policy triggers. This is an older, independent finding about people and permission dialogs in another setting, and it points the same way: a person asked to approve is a weak gate. It is not a measurement of agent approval requests.
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md): **touches** it only through the paper's Section 6, which cites this report for the point that humans make poor gatekeepers. The report is not about injection.
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md): **no change**. The report concerns a permission list shown to a person, not capabilities passed between components.

## For Silent Zero

The paper's Section 6 uses the two figures (17 per cent, 3 per cent) in one sentence and attributes them to this report. Both match the abstract: the 17 per cent is stated for the survey and the laboratory study alike, the 3 per cent for survey respondents. The paper's phrase "at install time" matches the abstract's "during installation". Checked against the abstract page only, not against the body.

Our reading: the report supports the design principle behind the broker, namely that the guarantee must not rest on a person reading a permission list. It does not say how a broker should word or time its requests; the abstract's recommendations are not available here. The [The broker](https://silentzero.ooo/wiki/design/broker.html.md) page's state does not change: the broker stays *tested first, proven as the target*, and this source does not bear on that.

## Related pages

- [The broker](https://silentzero.ooo/wiki/design/broker.html.md)
- [Object capabilities](https://silentzero.ooo/wiki/concepts/object-capabilities.html.md)
- [Prompt injection](https://silentzero.ooo/wiki/concepts/prompt-injection.html.md)
