# المساهمة / Contributing

**بالعربي:** أي تحدي جديد لازم يكون ليه وصف عربي، وتلميح، وحل في `solutions/`، وإجابة واحدة بس.
ضيفه في `tools/build.py` (القايمة `SPECS` ودالة البناء)، وشغّل `python3 tools/build.py` وبعده
`python3 tools/verify.py`. لو التحقق مافيش لاقي الإجابة، التحدي مش جاهز. مفيش أي ملف بيتنفّذ على
جهاز المتعلم من غير ما يكون واضح إنه تحدي، ومفيش أي حاجة بتعمل طلبات على الإنترنت.

**In English:** every new challenge needs an Arabic brief, a hint, a solution in `solutions/`, and
exactly one answer. Add it to `tools/build.py` (the `SPECS` list and a builder function), then run
`python3 tools/build.py` followed by `python3 tools/verify.py`. If the verifier cannot find the
answer, the challenge is not ready. Nothing in the lab runs on a learner's machine without being
clearly a challenge, and nothing makes a network request.

Pull requests should change one challenge or one fix per PR.
