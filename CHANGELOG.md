### v1.0.0

- 新增：初始版本。提供了 `AnonymousClient` 和 `AuthenticatedClient` 两种客户端的较完整的实现。

### v1.1.0

- 新增：`AnonymousClient` 支持访问需要密码的分享链接。

### v1.2.0

- 新增：`browse_folder` 支持 `marker` 分页参数，`walk_folder` 自动翻页。
- 新增：`AnonymousClient.walk_folder`。
- 修复：`UserIdentity.type` 放宽为字符串，兼容空值。
