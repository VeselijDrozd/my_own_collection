# Ansible Collection - my_own_namespace.yandex_cloud_elk

Коллекция Ansible для работы с демонстрационными задачами: создание текстовых файлов на целевых хостах с заданным содержимым.

## Требования

- Ansible 2.9 или новее
- Python 3.6+

## Установка

Установка из архива (после сборки коллекции):

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
```

Установка из исходников (из корня репозитория коллекции):

```bash
ansible-galaxy collection build
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-*.tar.gz
```

## Содержимое коллекции

### Роли

| Роль | Описание |
|------|----------|
| `single_task_role` | Создаёт текстовый файл с заданным содержимым на целевом хосте. Использует модуль `my_own_module`. |

**Переменные роли** (в `defaults/main.yml`):

- `path` — путь к файлу на целевом хосте (по умолчанию: `/tmp/ansible_my_own_module_demo.txt`)
- `content` — содержимое файла (многострочный текст)

### Модули

| Модуль | Описание |
|--------|----------|
| `my_own_module` | Создаёт текстовый файл по указанному пути с заданным содержимым. Идемпотентен: если файл уже существует и содержимое совпадает, изменений не вносит. При необходимости создаёт родительские каталоги. |

**Параметры модуля:**

- `path` (обязательный) — путь к файлу на целевом хосте
- `content` (обязательный) — строка с содержимым файла

## Примеры использования

### Использование роли в плейбуке

```yaml
---
- name: Single task playbook using single_task_role
  hosts: localhost
  connection: local
  gather_facts: false
  collections:
    - my_own_namespace.yandex_cloud_elk

  roles:
    - my_own_namespace.yandex_cloud_elk.single_task_role
```

С переопределением переменных:

```yaml
- name: Create custom file
  hosts: localhost
  collections:
    - my_own_namespace.yandex_cloud_elk
  roles:
    - role: my_own_namespace.yandex_cloud_elk.single_task_role
      vars:
        path: /tmp/my_file.txt
        content: |
          Custom content here.
```

### Использование модуля в задачах

```yaml
- name: Create a file with content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/hello.txt
    content: "Hello, World!"

- name: Create a config file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /etc/myapp/settings.conf
    content: |
      option1=value1
      option2=value2
```

## Лицензия

GPL-2.0-or-later

## Авторы

- your name <example@domain.com>
