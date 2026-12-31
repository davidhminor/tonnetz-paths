# Working on Tonnetz Paths

Keep main playable. Start each feature from current main on a short branch such as feature/save-paths. Regular collaborators use branches in this repository.

- Commit one working change at a time. Push the branch after a useful checkpoint, before switching machines, and at the end of a session.
- Open a pull request when the feature is ready to try. Include the musical effect, a reproducible example, and the tests run. For a visual change include a screenshot with no personal data.
- Run the README checks and play a short path on both views. Merge after checks pass and the behavior sounds right. Tag versions worth revisiting, especially before a major experiment.
- Keep index.html self-contained. Keep credentials, personal recordings, generated media and local environments out of commits.

For bugs, give browser, device, exact steps, and expected versus actual behavior. See SECURITY.md for sensitive reports.
