#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Create a text file on the remote host with specified content

version_added: "1.0.0"

description:
    - Creates a text file at the path specified by I(path) with the content specified by I(content).
    - If the file already exists and has the same content, no change is made (idempotent).
    - Parent directories are created if they do not exist.

options:
    path:
        description: Absolute or relative path where the file should be created on the remote host.
        required: true
        type: path
    content:
        description: Content to write to the file.
        required: true
        type: str

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/hello.txt
    content: "Hello, World!"

- name: Create a config file in a custom directory
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /etc/myapp/settings.conf
    content: |
      option1=value1
      option2=value2
'''

RETURN = r'''
path:
    description: The path where the file was created or updated.
    type: str
    returned: always
    sample: /tmp/hello.txt
changed:
    description: Whether the module created or modified the file.
    type: bool
    returned: always
'''

import os

from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='path', required=True),
        content=dict(type='str', required=True),
    )

    result = dict(
        changed=False,
        path='',
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True,
    )

    path = module.params['path']
    content = module.params['content']
    result['path'] = path

    try:
        content_bytes = content.encode('utf-8')
        if os.path.isfile(path):
            with open(path, 'rb') as f:
                existing = f.read()
            if existing == content_bytes:
                module.exit_json(**result)
            result['changed'] = True
        else:
            result['changed'] = True

        if module.check_mode:
            module.exit_json(**result)

        dirname = os.path.dirname(path)
        if dirname:
            os.makedirs(dirname, exist_ok=True)
        with open(path, 'wb') as f:
            f.write(content_bytes)
        module.exit_json(**result)

    except OSError as e:
        module.fail_json(msg='Failed to create or write file: %s' % e, **result)


def main():
    run_module()


if __name__ == '__main__':
    main()
