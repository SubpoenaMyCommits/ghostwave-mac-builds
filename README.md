# ghostwave-mac-builds

macOS build of the GhostWave app. The workflow clones the app from its private
GitLab project with the `GITLAB_TOKEN` secret, builds on GitHub's macOS runners,
keeps the zip as a workflow artifact, and, when a release tag is given, uploads
it to that GitLab release.

Secret: `GITLAB_TOKEN` (GitLab personal access token with `read_repository` and `api`).

    gh workflow run macos.yml -R SubpoenaMyCommits/ghostwave-mac-builds -f tag=app-v0.1.0-dev.45
