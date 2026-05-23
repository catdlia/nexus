# Context for LLM

### Project Structure:
```text
./
    README.md
    index.html
    package-lock.json
    package.json
    postcss.config.js
    tailwind.config.js
    vite.config.js
    FRONT.md
    GEMINI.md
    NODE_BLOCKS.md
    SYSTEM.md
    docker-compose.yml
    main.py
    final_architecture.md
    tools/
        base_tool.py
        web_search.py
        file_system.py
        http_request.py
        python_executor.py
    vector_db/
        memory.py
        tool_registry.py
    engine/
        dag_orchestrator.py
        copilot.py
        graph_compiler.py
        react_loop.py
        tool_generator.py
        consensus.py
    k8s/
        frontend-deployment.yaml
        frontend-service.yaml
    src/
        index.css
        main.jsx
        App.jsx
        api/
            client.js
            services.js
        components/
            editor/
                MonacoWrapper.jsx
            flow/
                NodePalette.jsx
                FlowCanvas.jsx
                nodes/
                    CriticNode.jsx
                    MainNode.jsx
                    SummaryNode.jsx
            layout/
                CopilotPanel.jsx
                Sidebar.jsx
                TopTabs.jsx
        store/
            useStore.js
    backend/
        logger.py
        models.py
        kafka_producer.py
        main.py
    workspace/
```

### File Contents:

**File: `README.md`**
```markdown
# ai-test

AI CI/CD Pipeline
```

**File: `index.html`**
```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>NEXUS IDE</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>

```

**File: `package-lock.json`**
```json
{
  "name": "nexus-ide",
  "version": "0.0.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "nexus-ide",
      "version": "0.0.0",
      "dependencies": {
        "@monaco-editor/react": "^4.6.0",
        "axios": "^1.16.1",
        "clsx": "^2.1.1",
        "js-yaml": "^4.1.0",
        "lucide-react": "^0.453.0",
        "react": "^18.3.1",
        "react-dom": "^18.3.1",
        "reactflow": "^11.11.4",
        "tailwind-merge": "^2.5.4",
        "zustand": "^4.5.5"
      },
      "devDependencies": {
        "@types/react": "^18.3.12",
        "@types/react-dom": "^18.3.1",
        "@vitejs/plugin-react": "^4.3.3",
        "autoprefixer": "^10.4.20",
        "postcss": "^8.4.47",
        "tailwindcss": "^3.4.14",
        "vite": "^5.4.10"
      }
    },
    "node_modules/@alloc/quick-lru": {
      "version": "5.2.0",
      "resolved": "https://registry.npmjs.org/@alloc/quick-lru/-/quick-lru-5.2.0.tgz",
      "integrity": "sha512-UrcABB+4bUrFABwbluTIBErXwvbsU/V7TZWfmbgJfbkwiBuziS9gxdODUyuiecfdGQ85jglMW6juS3+z5TsKLw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/@babel/code-frame": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.0.tgz",
      "integrity": "sha512-9NhCeYjq9+3uxgdtp20LSiJXJvN0FeCtNGpJxuMFZ1Kv3cWUNb6DOhJwUvcVCzKGR66cw4njwM6hrJLqgOwbcw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-validator-identifier": "^7.28.5",
        "js-tokens": "^4.0.0",
        "picocolors": "^1.1.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/compat-data": {
      "version": "7.29.3",
      "resolved": "https://registry.npmjs.org/@babel/compat-data/-/compat-data-7.29.3.tgz",
      "integrity": "sha512-LIVqM46zQWZhj17qA8wb4nW/ixr2y1Nw+r1etiAWgRM6U1IqP+LNhL1yg440jYZR72jCWcWbLWzIosH+uP1fqg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/core": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/core/-/core-7.29.0.tgz",
      "integrity": "sha512-CGOfOJqWjg2qW/Mb6zNsDm+u5vFQ8DxXfbM09z69p5Z6+mE1ikP2jUXw+j42Pf1XTYED2Rni5f95npYeuwMDQA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.0",
        "@babel/generator": "^7.29.0",
        "@babel/helper-compilation-targets": "^7.28.6",
        "@babel/helper-module-transforms": "^7.28.6",
        "@babel/helpers": "^7.28.6",
        "@babel/parser": "^7.29.0",
        "@babel/template": "^7.28.6",
        "@babel/traverse": "^7.29.0",
        "@babel/types": "^7.29.0",
        "@jridgewell/remapping": "^2.3.5",
        "convert-source-map": "^2.0.0",
        "debug": "^4.1.0",
        "gensync": "^1.0.0-beta.2",
        "json5": "^2.2.3",
        "semver": "^6.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/babel"
      }
    },
    "node_modules/@babel/generator": {
      "version": "7.29.1",
      "resolved": "https://registry.npmjs.org/@babel/generator/-/generator-7.29.1.tgz",
      "integrity": "sha512-qsaF+9Qcm2Qv8SRIMMscAvG4O3lJ0F1GuMo5HR/Bp02LopNgnZBC/EkbevHFeGs4ls/oPz9v+Bsmzbkbe+0dUw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.29.0",
        "@babel/types": "^7.29.0",
        "@jridgewell/gen-mapping": "^0.3.12",
        "@jridgewell/trace-mapping": "^0.3.28",
        "jsesc": "^3.0.2"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-compilation-targets": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-compilation-targets/-/helper-compilation-targets-7.28.6.tgz",
      "integrity": "sha512-JYtls3hqi15fcx5GaSNL7SCTJ2MNmjrkHXg4FSpOA/grxK8KwyZ5bubHsCq8FXCkua6xhuaaBit+3b7+VZRfcA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/compat-data": "^7.28.6",
        "@babel/helper-validator-option": "^7.27.1",
        "browserslist": "^4.24.0",
        "lru-cache": "^5.1.1",
        "semver": "^6.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-globals": {
      "version": "7.28.0",
      "resolved": "https://registry.npmjs.org/@babel/helper-globals/-/helper-globals-7.28.0.tgz",
      "integrity": "sha512-+W6cISkXFa1jXsDEdYA8HeevQT/FULhxzR99pxphltZcVaugps53THCeiWA8SguxxpSp3gKPiuYfSWopkLQ4hw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-imports": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.28.6.tgz",
      "integrity": "sha512-l5XkZK7r7wa9LucGw9LwZyyCUscb4x37JWTPz7swwFE/0FMQAGpiWUZn8u9DzkSBWEcK25jmvubfpw2dnAMdbw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/traverse": "^7.28.6",
        "@babel/types": "^7.28.6"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-transforms": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-module-transforms/-/helper-module-transforms-7.28.6.tgz",
      "integrity": "sha512-67oXFAYr2cDLDVGLXTEABjdBJZ6drElUSI7WKp70NrpyISso3plG9SAGEF6y7zbha/wOzUByWWTJvEDVNIUGcA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-module-imports": "^7.28.6",
        "@babel/helper-validator-identifier": "^7.28.5",
        "@babel/traverse": "^7.28.6"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0"
      }
    },
    "node_modules/@babel/helper-plugin-utils": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-plugin-utils/-/helper-plugin-utils-7.28.6.tgz",
      "integrity": "sha512-S9gzZ/bz83GRysI7gAD4wPT/AI3uCnY+9xn+Mx/KPs2JwHJIz1W8PZkg2cqyt3RNOBM8ejcXhV6y8Og7ly/Dug==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-string-parser": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/helper-string-parser/-/helper-string-parser-7.27.1.tgz",
      "integrity": "sha512-qMlSxKbpRlAridDExk92nSobyDdpPijUq2DW6oDnUqd0iOGxmQjyqhMIihI9+zv4LPyZdRje2cavWPbCbWm3eA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-identifier": {
      "version": "7.28.5",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.28.5.tgz",
      "integrity": "sha512-qSs4ifwzKJSV39ucNjsvc6WVHs6b7S03sOh2OcHF9UHfVPqWWALUsNUVzhSBiItjRZoLHx7nIarVjqKVusUZ1Q==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-option": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-option/-/helper-validator-option-7.27.1.tgz",
      "integrity": "sha512-YvjJow9FxbhFFKDSuFnVCe2WxXk1zWc22fFePVNEaWJEu8IrZVlda6N0uHwzZrUM1il7NC9Mlp4MaJYbYd9JSg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helpers": {
      "version": "7.29.2",
      "resolved": "https://registry.npmjs.org/@babel/helpers/-/helpers-7.29.2.tgz",
      "integrity": "sha512-HoGuUs4sCZNezVEKdVcwqmZN8GoHirLUcLaYVNBK2J0DadGtdcqgr3BCbvH8+XUo4NGjNl3VOtSjEKNzqfFgKw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/template": "^7.28.6",
        "@babel/types": "^7.29.0"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/parser": {
      "version": "7.29.3",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.3.tgz",
      "integrity": "sha512-b3ctpQwp+PROvU/cttc4OYl4MzfJUWy6FZg+PMXfzmt/+39iHVF0sDfqay8TQM3JA2EUOyKcFZt75jWriQijsA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.29.0"
      },
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/plugin-transform-react-jsx-self": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/plugin-transform-react-jsx-self/-/plugin-transform-react-jsx-self-7.27.1.tgz",
      "integrity": "sha512-6UzkCs+ejGdZ5mFFC/OCUrv028ab2fp1znZmCZjAOBKiBK2jXD1O+BPSfX8X2qjJ75fZBMSnQn3Rq2mrBJK2mw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-plugin-utils": "^7.27.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@babel/plugin-transform-react-jsx-source": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/plugin-transform-react-jsx-source/-/plugin-transform-react-jsx-source-7.27.1.tgz",
      "integrity": "sha512-zbwoTsBruTeKB9hSq73ha66iFeJHuaFkUbwvqElnygoNbj/jHRsSeokowZFN3CZ64IvEqcmmkVe89OPXc7ldAw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-plugin-utils": "^7.27.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@babel/template": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/template/-/template-7.28.6.tgz",
      "integrity": "sha512-YA6Ma2KsCdGb+WC6UpBVFJGXL58MDA6oyONbjyF/+5sBgxY/dwkhLogbMT2GXXyU84/IhRw/2D1Os1B/giz+BQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.28.6",
        "@babel/parser": "^7.28.6",
        "@babel/types": "^7.28.6"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/traverse": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/traverse/-/traverse-7.29.0.tgz",
      "integrity": "sha512-4HPiQr0X7+waHfyXPZpWPfWL/J7dcN1mx9gL6WdQVMbPnF3+ZhSMs8tCxN7oHddJE9fhNE7+lxdnlyemKfJRuA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.0",
        "@babel/generator": "^7.29.0",
        "@babel/helper-globals": "^7.28.0",
        "@babel/parser": "^7.29.0",
        "@babel/template": "^7.28.6",
        "@babel/types": "^7.29.0",
        "debug": "^4.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/types": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.0.tgz",
      "integrity": "sha512-LwdZHpScM4Qz8Xw2iKSzS+cfglZzJGvofQICy7W7v4caru4EaAmyUuO6BGrbyQ2mYV11W0U8j5mBhd14dd3B0A==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.27.1",
        "@babel/helper-validator-identifier": "^7.28.5"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@esbuild/aix-ppc64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/aix-ppc64/-/aix-ppc64-0.21.5.tgz",
      "integrity": "sha512-1SDgH6ZSPTlggy1yI6+Dbkiz8xzpHJEVAlF/AM1tHPLsf5STom9rwtjE4hKAF20FfXXNTFqEYXyJNWh1GiZedQ==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-arm": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm/-/android-arm-0.21.5.tgz",
      "integrity": "sha512-vCPvzSjpPHEi1siZdlvAlsPxXl7WbOVUBBAowWug4rJHb68Ox8KualB+1ocNvT5fjv6wpkX6o/iEpbDrf68zcg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm64/-/android-arm64-0.21.5.tgz",
      "integrity": "sha512-c0uX9VAUBQ7dTDCjq+wdyGLowMdtR/GoC2U5IYk/7D1H1JYC0qseD7+11iMP2mRLN9RcCMRcjC4YMclCzGwS/A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-x64/-/android-x64-0.21.5.tgz",
      "integrity": "sha512-D7aPRUUNHRBwHxzxRvp856rjUHRFW1SdQATKXH2hqA0kAZb1hKmi02OpYRacl0TxIGz/ZmXWlbZgjwWYaCakTA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/darwin-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-arm64/-/darwin-arm64-0.21.5.tgz",
      "integrity": "sha512-DwqXqZyuk5AiWWf3UfLiRDJ5EDd49zg6O9wclZ7kUMv2WRFr4HKjXp/5t8JZ11QbQfUS6/cRCKGwYhtNAY88kQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/darwin-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-x64/-/darwin-x64-0.21.5.tgz",
      "integrity": "sha512-se/JjF8NlmKVG4kNIuyWMV/22ZaerB+qaSi5MdrXtd6R08kvs2qCN4C09miupktDitvh8jRFflwGFBQcxZRjbw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/freebsd-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-arm64/-/freebsd-arm64-0.21.5.tgz",
      "integrity": "sha512-5JcRxxRDUJLX8JXp/wcBCy3pENnCgBR9bN6JsY4OmhfUtIHe3ZW0mawA7+RDAcMLrMIZaf03NlQiX9DGyB8h4g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/freebsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-x64/-/freebsd-x64-0.21.5.tgz",
      "integrity": "sha512-J95kNBj1zkbMXtHVH29bBriQygMXqoVQOQYA+ISs0/2l3T9/kj42ow2mpqerRBxDJnmkUDCaQT/dfNXWX/ZZCQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-arm": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm/-/linux-arm-0.21.5.tgz",
      "integrity": "sha512-bPb5AHZtbeNGjCKVZ9UGqGwo8EUu4cLq68E95A53KlxAPRmUyYv2D6F0uUI65XisGOL1hBP5mTronbgo+0bFcA==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm64/-/linux-arm64-0.21.5.tgz",
      "integrity": "sha512-ibKvmyYzKsBeX8d8I7MH/TMfWDXBF3db4qM6sy+7re0YXya+K1cem3on9XgdT2EQGMu4hQyZhan7TeQ8XkGp4Q==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-ia32": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ia32/-/linux-ia32-0.21.5.tgz",
      "integrity": "sha512-YvjXDqLRqPDl2dvRODYmmhz4rPeVKYvppfGYKSNGdyZkA01046pLWyRKKI3ax8fbJoK5QbxblURkwK/MWY18Tg==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-loong64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-loong64/-/linux-loong64-0.21.5.tgz",
      "integrity": "sha512-uHf1BmMG8qEvzdrzAqg2SIG/02+4/DHB6a9Kbya0XDvwDEKCoC8ZRWI5JJvNdUjtciBGFQ5PuBlpEOXQj+JQSg==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-mips64el": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-mips64el/-/linux-mips64el-0.21.5.tgz",
      "integrity": "sha512-IajOmO+KJK23bj52dFSNCMsz1QP1DqM6cwLUv3W1QwyxkyIWecfafnI555fvSGqEKwjMXVLokcV5ygHW5b3Jbg==",
      "cpu": [
        "mips64el"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-ppc64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ppc64/-/linux-ppc64-0.21.5.tgz",
      "integrity": "sha512-1hHV/Z4OEfMwpLO8rp7CvlhBDnjsC3CttJXIhBi+5Aj5r+MBvy4egg7wCbe//hSsT+RvDAG7s81tAvpL2XAE4w==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-riscv64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-riscv64/-/linux-riscv64-0.21.5.tgz",
      "integrity": "sha512-2HdXDMd9GMgTGrPWnJzP2ALSokE/0O5HhTUvWIbD3YdjME8JwvSCnNGBnTThKGEB91OZhzrJ4qIIxk/SBmyDDA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-s390x": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-s390x/-/linux-s390x-0.21.5.tgz",
      "integrity": "sha512-zus5sxzqBJD3eXxwvjN1yQkRepANgxE9lgOW2qLnmr8ikMTphkjgXu1HR01K4FJg8h1kEEDAqDcZQtbrRnB41A==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-x64/-/linux-x64-0.21.5.tgz",
      "integrity": "sha512-1rYdTpyv03iycF1+BhzrzQJCdOuAOtaqHTWJZCWvijKD2N5Xu0TtVC8/+1faWqcP9iBCWOmjmhoH94dH82BxPQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/netbsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-x64/-/netbsd-x64-0.21.5.tgz",
      "integrity": "sha512-Woi2MXzXjMULccIwMnLciyZH4nCIMpWQAs049KEeMvOcNADVxo0UBIQPfSmxB3CWKedngg7sWZdLvLczpe0tLg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/openbsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-x64/-/openbsd-x64-0.21.5.tgz",
      "integrity": "sha512-HLNNw99xsvx12lFBUwoT8EVCsSvRNDVxNpjZ7bPn947b8gJPzeHWyNVhFsaerc0n3TsbOINvRP2byTZ5LKezow==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/sunos-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/sunos-x64/-/sunos-x64-0.21.5.tgz",
      "integrity": "sha512-6+gjmFpfy0BHU5Tpptkuh8+uw3mnrvgs+dSPQXQOv3ekbordwnzTVEb4qnIvQcYXq6gzkyTnoZ9dZG+D4garKg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-arm64/-/win32-arm64-0.21.5.tgz",
      "integrity": "sha512-Z0gOTd75VvXqyq7nsl93zwahcTROgqvuAcYDUr+vOv8uHhNSKROyU961kgtCD1e95IqPKSQKH7tBTslnS3tA8A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-ia32": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-ia32/-/win32-ia32-0.21.5.tgz",
      "integrity": "sha512-SWXFF1CL2RVNMaVs+BBClwtfZSvDgtL//G/smwAc5oVK/UPu2Gu9tIaRgFmYFFKrmg3SyAjSrElf0TiJ1v8fYA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-x64/-/win32-x64-0.21.5.tgz",
      "integrity": "sha512-tQd/1efJuzPC6rCFwEvLtci/xNFcTZknmXs98FYDfGE4wP9ClFV98nyKrzJKVPMhdDnjzLhdUyMX4PsQAPjwIw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@jridgewell/gen-mapping": {
      "version": "0.3.13",
      "resolved": "https://registry.npmjs.org/@jridgewell/gen-mapping/-/gen-mapping-0.3.13.tgz",
      "integrity": "sha512-2kkt/7niJ6MgEPxF0bYdQ6etZaA+fQvDcLKckhy1yIQOzaoKjBBjSj63/aLVjYE3qhRt5dvM+uUyfCg6UKCBbA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/sourcemap-codec": "^1.5.0",
        "@jridgewell/trace-mapping": "^0.3.24"
      }
    },
    "node_modules/@jridgewell/remapping": {
      "version": "2.3.5",
      "resolved": "https://registry.npmjs.org/@jridgewell/remapping/-/remapping-2.3.5.tgz",
      "integrity": "sha512-LI9u/+laYG4Ds1TDKSJW2YPrIlcVYOwi2fUC6xB43lueCjgxV4lffOCZCtYFiH6TNOX+tQKXx97T4IKHbhyHEQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/gen-mapping": "^0.3.5",
        "@jridgewell/trace-mapping": "^0.3.24"
      }
    },
    "node_modules/@jridgewell/resolve-uri": {
      "version": "3.1.2",
      "resolved": "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz",
      "integrity": "sha512-bRISgCIjP20/tbWSPWMEi54QVPRZExkuD9lJL+UIxUKtwVJA8wW1Trb1jMs1RFXo1CBTNZ/5hpC9QvmKWdopKw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@jridgewell/sourcemap-codec": {
      "version": "1.5.5",
      "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.5.5.tgz",
      "integrity": "sha512-cYQ9310grqxueWbl+WuIUIaiUaDcj7WOq5fVhEljNVgRfOUhY9fy2zTvfoqWsnebh8Sl70VScFbICvJnLKB0Og==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@jridgewell/trace-mapping": {
      "version": "0.3.31",
      "resolved": "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz",
      "integrity": "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/resolve-uri": "^3.1.0",
        "@jridgewell/sourcemap-codec": "^1.4.14"
      }
    },
    "node_modules/@monaco-editor/loader": {
      "version": "1.7.0",
      "resolved": "https://registry.npmjs.org/@monaco-editor/loader/-/loader-1.7.0.tgz",
      "integrity": "sha512-gIwR1HrJrrx+vfyOhYmCZ0/JcWqG5kbfG7+d3f/C1LXk2EvzAbHSg3MQ5lO2sMlo9izoAZ04shohfKLVT6crVA==",
      "license": "MIT",
      "dependencies": {
        "state-local": "^1.0.6"
      }
    },
    "node_modules/@monaco-editor/react": {
      "version": "4.7.0",
      "resolved": "https://registry.npmjs.org/@monaco-editor/react/-/react-4.7.0.tgz",
      "integrity": "sha512-cyzXQCtO47ydzxpQtCGSQGOC8Gk3ZUeBXFAxD+CWXYFo5OqZyZUonFl0DwUlTyAfRHntBfw2p3w4s9R6oe1eCA==",
      "license": "MIT",
      "dependencies": {
        "@monaco-editor/loader": "^1.5.0"
      },
      "peerDependencies": {
        "monaco-editor": ">= 0.25.0 < 1",
        "react": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0",
        "react-dom": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0"
      }
    },
    "node_modules/@nodelib/fs.scandir": {
      "version": "2.1.5",
      "resolved": "https://registry.npmjs.org/@nodelib/fs.scandir/-/fs.scandir-2.1.5.tgz",
      "integrity": "sha512-vq24Bq3ym5HEQm2NKCr3yXDwjc7vTsEThRDnkp2DK9p1uqLR+DHurm/NOTo0KG7HYHU7eppKZj3MyqYuMBf62g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@nodelib/fs.stat": "2.0.5",
        "run-parallel": "^1.1.9"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/@nodelib/fs.stat": {
      "version": "2.0.5",
      "resolved": "https://registry.npmjs.org/@nodelib/fs.stat/-/fs.stat-2.0.5.tgz",
      "integrity": "sha512-RkhPPp2zrqDAQA/2jNhnztcPAlv64XdhIp7a7454A5ovI7Bukxgt7MX7udwAu3zg1DcpPU0rz3VV1SeaqvY4+A==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/@nodelib/fs.walk": {
      "version": "1.2.8",
      "resolved": "https://registry.npmjs.org/@nodelib/fs.walk/-/fs.walk-1.2.8.tgz",
      "integrity": "sha512-oGB+UxlgWcgQkgwo8GcEGwemoTFt3FIO9ababBmaGwXIoBKZ+GTy0pP185beGg7Llih/NSHSV2XAs1lnznocSg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@nodelib/fs.scandir": "2.1.5",
        "fastq": "^1.6.0"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/@reactflow/background": {
      "version": "11.3.14",
      "resolved": "https://registry.npmjs.org/@reactflow/background/-/background-11.3.14.tgz",
      "integrity": "sha512-Gewd7blEVT5Lh6jqrvOgd4G6Qk17eGKQfsDXgyRSqM+CTwDqRldG2LsWN4sNeno6sbqVIC2fZ+rAUBFA9ZEUDA==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.3",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/controls": {
      "version": "11.2.14",
      "resolved": "https://registry.npmjs.org/@reactflow/controls/-/controls-11.2.14.tgz",
      "integrity": "sha512-MiJp5VldFD7FrqaBNIrQ85dxChrG6ivuZ+dcFhPQUwOK3HfYgX2RHdBua+gx+40p5Vw5It3dVNp/my4Z3jF0dw==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.3",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/core": {
      "version": "11.11.4",
      "resolved": "https://registry.npmjs.org/@reactflow/core/-/core-11.11.4.tgz",
      "integrity": "sha512-H4vODklsjAq3AMq6Np4LE12i1I4Ta9PrDHuBR9GmL8uzTt2l2jh4CiQbEMpvMDcp7xi4be0hgXj+Ysodde/i7Q==",
      "license": "MIT",
      "dependencies": {
        "@types/d3": "^7.4.0",
        "@types/d3-drag": "^3.0.1",
        "@types/d3-selection": "^3.0.3",
        "@types/d3-zoom": "^3.0.1",
        "classcat": "^5.0.3",
        "d3-drag": "^3.0.0",
        "d3-selection": "^3.0.0",
        "d3-zoom": "^3.0.0",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/minimap": {
      "version": "11.7.14",
      "resolved": "https://registry.npmjs.org/@reactflow/minimap/-/minimap-11.7.14.tgz",
      "integrity": "sha512-mpwLKKrEAofgFJdkhwR5UQ1JYWlcAAL/ZU/bctBkuNTT1yqV+y0buoNVImsRehVYhJwffSWeSHaBR5/GJjlCSQ==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "@types/d3-selection": "^3.0.3",
        "@types/d3-zoom": "^3.0.1",
        "classcat": "^5.0.3",
        "d3-selection": "^3.0.0",
        "d3-zoom": "^3.0.0",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/node-resizer": {
      "version": "2.2.14",
      "resolved": "https://registry.npmjs.org/@reactflow/node-resizer/-/node-resizer-2.2.14.tgz",
      "integrity": "sha512-fwqnks83jUlYr6OHcdFEedumWKChTHRGw/kbCxj0oqBd+ekfs+SIp4ddyNU0pdx96JIm5iNFS0oNrmEiJbbSaA==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.4",
        "d3-drag": "^3.0.0",
        "d3-selection": "^3.0.0",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/node-toolbar": {
      "version": "1.3.14",
      "resolved": "https://registry.npmjs.org/@reactflow/node-toolbar/-/node-toolbar-1.3.14.tgz",
      "integrity": "sha512-rbynXQnH/xFNu4P9H+hVqlEUafDCkEoCy0Dg9mG22Sg+rY/0ck6KkrAQrYrTgXusd+cEJOMK0uOOFCK2/5rSGQ==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.3",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@rolldown/pluginutils": {
      "version": "1.0.0-beta.27",
      "resolved": "https://registry.npmjs.org/@rolldown/pluginutils/-/pluginutils-1.0.0-beta.27.tgz",
      "integrity": "sha512-+d0F4MKMCbeVUJwG96uQ4SgAznZNSq93I3V+9NHA4OpvqG8mRCpGdKmK8l/dl02h2CCDHwW2FqilnTyDcAnqjA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@rollup/rollup-android-arm-eabi": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm-eabi/-/rollup-android-arm-eabi-4.60.4.tgz",
      "integrity": "sha512-F5QXMSiFebS9hKZj02XhWLLnRpJ3B3AROP0tWbFBSj+6kCbg5m9j5JoHKd4mmSVy5mS/IMQloYgYxCuJC0fxEQ==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm64/-/rollup-android-arm64-4.60.4.tgz",
      "integrity": "sha512-GxxTKApUpzRhof7poWvCJHRF51C67u1R7D6DiluBE8wKU1u5GWE8t+v81JvJYtbawoBFX1hLv5Ei4eVjkWokaw==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-darwin-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-arm64/-/rollup-darwin-arm64-4.60.4.tgz",
      "integrity": "sha512-tua0TaJxMOB1R0V0RS1jFZ/RpURFDJIOR2A6jWwQeawuFyS4gBW+rntLRaQd0EQ4bd6Vp44Z2rXW+YYDBsj6IA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-darwin-x64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-x64/-/rollup-darwin-x64-4.60.4.tgz",
      "integrity": "sha512-CSKq7MsP+5PFIcydhAiR1K0UhEI1A2jWXVKHPCBZ151yOutENwvnPocgVHkivu2kviURtCEB6zUQw0vs8RrhMg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-arm64/-/rollup-freebsd-arm64-4.60.4.tgz",
      "integrity": "sha512-+O8OkVdyvXMtJEciu2wS/pzm1IxntEEQx3z5TAVy4l32G0etZn+RsA48ARRrFm6Ri8fvqPQfgrvNxSjKAbnd3g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-x64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-x64/-/rollup-freebsd-x64-4.60.4.tgz",
      "integrity": "sha512-Iw3oMskH3AfNuhU0MSN7vNbdi4me/NiYo2azqPz/Le16zHSa+3RRmliCMWWQmh4lcndccU40xcJuTYJZxNo/lw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-gnueabihf": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-gnueabihf/-/rollup-linux-arm-gnueabihf-4.60.4.tgz",
      "integrity": "sha512-EIPRXTVQpHyF8WOo219AD2yEltPehLTcTMz2fn6JsatLYSzQf00hj3rulF+yauOlF9/FtM2WpkT/hJh/KJFGhA==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-musleabihf": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-musleabihf/-/rollup-linux-arm-musleabihf-4.60.4.tgz",
      "integrity": "sha512-J3Yh9PzzF1Ovah2At+lHiGQdsYgArxBbXv/zHfSyaiFQEqvNv7DcW98pCrmdjCZBrqBiKrKKe2V+aaSGWuBe/w==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-gnu/-/rollup-linux-arm64-gnu-4.60.4.tgz",
      "integrity": "sha512-BFDEZMYfUvLn37ONE1yMBojPxnMlTFsdyNoqncT0qFq1mAfllL+ATMMJd8TeuVMiX84s1KbcxcZbXInmcO2mRg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-musl/-/rollup-linux-arm64-musl-4.60.4.tgz",
      "integrity": "sha512-pc9EYOSlOgdQ2uPl1o9PF6/kLSgaUosia7gOuS8mB69IxJvlclko1MECXysjs5ryez1/5zjYqx3+xYU0TU6R1A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-gnu/-/rollup-linux-loong64-gnu-4.60.4.tgz",
      "integrity": "sha512-NxnomyxYerDh5n4iLrNa+sH+Z+U4BMEE46V2PgQ/hoB909i8gV1M5wPojWg9fk1jWpO3IQnOs20K4wyZuFLEFQ==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-musl/-/rollup-linux-loong64-musl-4.60.4.tgz",
      "integrity": "sha512-nbJnQ8a3z1mtmrwImCYhc6BGpThAyYVRQxw9uKSKG4wR6aAYno9sVjJ0zaZcW9BPJX1GbrDPf+SvdWjgTuDmnw==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-gnu/-/rollup-linux-ppc64-gnu-4.60.4.tgz",
      "integrity": "sha512-2EU6acNrQLd8tYvo/LXW535wupT3m6fo7HKo6lr7ktQoItxTyOL1ZCR/GfGCuXl2vR+zmfI6eRXkSemafv+iVg==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-musl/-/rollup-linux-ppc64-musl-4.60.4.tgz",
      "integrity": "sha512-WeBtoMuaMxiiIrO2IYP3xs6GMWkJP2C0EoT8beTLkUPmzV1i/UcOSVw1d5r9KBODtHKilG5yFxsGRnBbK3wJ4A==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-gnu/-/rollup-linux-riscv64-gnu-4.60.4.tgz",
      "integrity": "sha512-FJHFfqpKUI3A10WrWKiFbBZ7yVbGT4q4B5o1qKFFojqpaYoh9LrQgqWCmmcxQzVSXYtyB5bzkXrYzlHTs21MYA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-musl/-/rollup-linux-riscv64-musl-4.60.4.tgz",
      "integrity": "sha512-mcEl6CUT5IAUmQf1m9FYSmVqCJlpQ8r8eyftFUHG8i9OhY7BkBXSUdnLH5DOf0wCOjcP9v/QO93zpmF1SptCCw==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-s390x-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-s390x-gnu/-/rollup-linux-s390x-gnu-4.60.4.tgz",
      "integrity": "sha512-ynt3JxVd2w2buzoKDWIyiV1pJW93xlQic1THVLXilz429oijRpSHivZAgp65KBu+cMcgf1eVVjdnTLvPxgCuoQ==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-gnu/-/rollup-linux-x64-gnu-4.60.4.tgz",
      "integrity": "sha512-Boiz5+MsaROEWDf+GGEwF8VMHGhlUoQMtIPjOgA5fv4osupqTVnJteQNKJwUcnUog2G55jYXH7KZFFiJe0TEzQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-musl/-/rollup-linux-x64-musl-4.60.4.tgz",
      "integrity": "sha512-+qfSY27qIrFfI/Hom04KYFw3GKZSGU4lXus51wsb5EuySfFlWRwjkKWoE9emgRw/ukoT4Udsj4W/+xxG8VbPKg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-openbsd-x64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openbsd-x64/-/rollup-openbsd-x64-4.60.4.tgz",
      "integrity": "sha512-VpTfOPHgVXEBeeR8hZ2O0F3aSso+JDWqTWmTmzcQKted54IAdUVbxE+j/MVxUsKa8L20HJhv3vUezVPoquqWjA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ]
    },
    "node_modules/@rollup/rollup-openharmony-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openharmony-arm64/-/rollup-openharmony-arm64-4.60.4.tgz",
      "integrity": "sha512-IPOsh5aRYuLv/nkU51X10Bf75Bsf6+gZdx1X+QP5QM6lIJFHHqbHLG0uJn/hWthzo13UAc2umiUorqZy3axoZg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ]
    },
    "node_modules/@rollup/rollup-win32-arm64-msvc": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-arm64-msvc/-/rollup-win32-arm64-msvc-4.60.4.tgz",
      "integrity": "sha512-4QzE9E81OohJ/HKzHhsqU+zcYYojVOXlFMs1DdyMT6qXl/niOH7AVElmmEdUNHHS/oRkc++d5k6Vy85zFs0DEw==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-ia32-msvc": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-ia32-msvc/-/rollup-win32-ia32-msvc-4.60.4.tgz",
      "integrity": "sha512-zTPgT1YuHHcd+Tmx7h8aml0FWFVelV5N54oHow9SLj+GfoDy/huQ+UV396N/C7KpMDMiPspRktzM1/0r1usYEA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-gnu/-/rollup-win32-x64-gnu-4.60.4.tgz",
      "integrity": "sha512-DRS4G7mi9lJxqEDezIkKCaUIKCrLUUDCUaCsTPCi/rtqaC6D/jjwslMQyiDU50Ka0JKpeXeRBFBAXwArY52vBw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-msvc": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-msvc/-/rollup-win32-x64-msvc-4.60.4.tgz",
      "integrity": "sha512-QVTUovf40zgTqlFVrKA1uXMVvU2QWEFWfAH8Wdc48IxLvrJMQVMBRjuQyUpzZCDkakImib9eVazbWlC6ksWtJw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@types/babel__core": {
      "version": "7.20.5",
      "resolved": "https://registry.npmjs.org/@types/babel__core/-/babel__core-7.20.5.tgz",
      "integrity": "sha512-qoQprZvz5wQFJwMDqeseRXWv3rqMvhgpbXFfVyWhbx9X47POIA6i/+dXefEmZKoAgOaTdaIgNSMqMIU61yRyzA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.20.7",
        "@babel/types": "^7.20.7",
        "@types/babel__generator": "*",
        "@types/babel__template": "*",
        "@types/babel__traverse": "*"
      }
    },
    "node_modules/@types/babel__generator": {
      "version": "7.27.0",
      "resolved": "https://registry.npmjs.org/@types/babel__generator/-/babel__generator-7.27.0.tgz",
      "integrity": "sha512-ufFd2Xi92OAVPYsy+P4n7/U7e68fex0+Ee8gSG9KX7eo084CWiQ4sdxktvdl0bOPupXtVJPY19zk6EwWqUQ8lg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.0.0"
      }
    },
    "node_modules/@types/babel__template": {
      "version": "7.4.4",
      "resolved": "https://registry.npmjs.org/@types/babel__template/-/babel__template-7.4.4.tgz",
      "integrity": "sha512-h/NUaSyG5EyxBIp8YRxo4RMe2/qQgvyowRwVMzhYhBCONbW8PUsg4lkFMrhgZhUe5z3L3MiLDuvyJ/CaPa2A8A==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.1.0",
        "@babel/types": "^7.0.0"
      }
    },
    "node_modules/@types/babel__traverse": {
      "version": "7.28.0",
      "resolved": "https://registry.npmjs.org/@types/babel__traverse/-/babel__traverse-7.28.0.tgz",
      "integrity": "sha512-8PvcXf70gTDZBgt9ptxJ8elBeBjcLOAcOtoO/mPJjtji1+CdGbHgm77om1GrsPxsiE+uXIpNSK64UYaIwQXd4Q==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.28.2"
      }
    },
    "node_modules/@types/d3": {
      "version": "7.4.3",
      "resolved": "https://registry.npmjs.org/@types/d3/-/d3-7.4.3.tgz",
      "integrity": "sha512-lZXZ9ckh5R8uiFVt8ogUNf+pIrK4EsWrx2Np75WvF/eTpJ0FMHNhjXk8CKEx/+gpHbNQyJWehbFaTvqmHWB3ww==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-array": "*",
        "@types/d3-axis": "*",
        "@types/d3-brush": "*",
        "@types/d3-chord": "*",
        "@types/d3-color": "*",
        "@types/d3-contour": "*",
        "@types/d3-delaunay": "*",
        "@types/d3-dispatch": "*",
        "@types/d3-drag": "*",
        "@types/d3-dsv": "*",
        "@types/d3-ease": "*",
        "@types/d3-fetch": "*",
        "@types/d3-force": "*",
        "@types/d3-format": "*",
        "@types/d3-geo": "*",
        "@types/d3-hierarchy": "*",
        "@types/d3-interpolate": "*",
        "@types/d3-path": "*",
        "@types/d3-polygon": "*",
        "@types/d3-quadtree": "*",
        "@types/d3-random": "*",
        "@types/d3-scale": "*",
        "@types/d3-scale-chromatic": "*",
        "@types/d3-selection": "*",
        "@types/d3-shape": "*",
        "@types/d3-time": "*",
        "@types/d3-time-format": "*",
        "@types/d3-timer": "*",
        "@types/d3-transition": "*",
        "@types/d3-zoom": "*"
      }
    },
    "node_modules/@types/d3-array": {
      "version": "3.2.2",
      "resolved": "https://registry.npmjs.org/@types/d3-array/-/d3-array-3.2.2.tgz",
      "integrity": "sha512-hOLWVbm7uRza0BYXpIIW5pxfrKe0W+D5lrFiAEYR+pb6w3N2SwSMaJbXdUfSEv+dT4MfHBLtn5js0LAWaO6otw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-axis": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-axis/-/d3-axis-3.0.6.tgz",
      "integrity": "sha512-pYeijfZuBd87T0hGn0FO1vQ/cgLk6E1ALJjfkC0oJ8cbwkZl3TpgS8bVBLZN+2jjGgg38epgxb2zmoGtSfvgMw==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-brush": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-brush/-/d3-brush-3.0.6.tgz",
      "integrity": "sha512-nH60IZNNxEcrh6L1ZSMNA28rj27ut/2ZmI3r96Zd+1jrZD++zD3LsMIjWlvg4AYrHn/Pqz4CF3veCxGjtbqt7A==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-chord": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-chord/-/d3-chord-3.0.6.tgz",
      "integrity": "sha512-LFYWWd8nwfwEmTZG9PfQxd17HbNPksHBiJHaKuY1XeqscXacsS2tyoo6OdRsjf+NQYeB6XrNL3a25E3gH69lcg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-color": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/@types/d3-color/-/d3-color-3.1.3.tgz",
      "integrity": "sha512-iO90scth9WAbmgv7ogoq57O9YpKmFBbmoEoCHDB2xMBY0+/KVrqAaCDyCE16dUspeOvIxFFRI+0sEtqDqy2b4A==",
      "license": "MIT"
    },
    "node_modules/@types/d3-contour": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-contour/-/d3-contour-3.0.6.tgz",
      "integrity": "sha512-BjzLgXGnCWjUSYGfH1cpdo41/hgdWETu4YxpezoztawmqsvCeep+8QGfiY6YbDvfgHz/DkjeIkkZVJavB4a3rg==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-array": "*",
        "@types/geojson": "*"
      }
    },
    "node_modules/@types/d3-delaunay": {
      "version": "6.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-delaunay/-/d3-delaunay-6.0.4.tgz",
      "integrity": "sha512-ZMaSKu4THYCU6sV64Lhg6qjf1orxBthaC161plr5KuPHo3CNm8DTHiLw/5Eq2b6TsNP0W0iJrUOFscY6Q450Hw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-dispatch": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-dispatch/-/d3-dispatch-3.0.7.tgz",
      "integrity": "sha512-5o9OIAdKkhN1QItV2oqaE5KMIiXAvDWBDPrD85e58Qlz1c1kI/J0NcqbEG88CoTwJrYe7ntUCVfeUl2UJKbWgA==",
      "license": "MIT"
    },
    "node_modules/@types/d3-drag": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-drag/-/d3-drag-3.0.7.tgz",
      "integrity": "sha512-HE3jVKlzU9AaMazNufooRJ5ZpWmLIoc90A37WU2JMmeq28w1FQqCZswHZ3xR+SuxYftzHq6WU6KJHvqxKzTxxQ==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-dsv": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-dsv/-/d3-dsv-3.0.7.tgz",
      "integrity": "sha512-n6QBF9/+XASqcKK6waudgL0pf/S5XHPPI8APyMLLUHd8NqouBGLsU8MgtO7NINGtPBtk9Kko/W4ea0oAspwh9g==",
      "license": "MIT"
    },
    "node_modules/@types/d3-ease": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/@types/d3-ease/-/d3-ease-3.0.2.tgz",
      "integrity": "sha512-NcV1JjO5oDzoK26oMzbILE6HW7uVXOHLQvHshBUW4UMdZGfiY6v5BeQwh9a9tCzv+CeefZQHJt5SRgK154RtiA==",
      "license": "MIT"
    },
    "node_modules/@types/d3-fetch": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-fetch/-/d3-fetch-3.0.7.tgz",
      "integrity": "sha512-fTAfNmxSb9SOWNB9IoG5c8Hg6R+AzUHDRlsXsDZsNp6sxAEOP0tkP3gKkNSO/qmHPoBFTxNrjDprVHDQDvo5aA==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-dsv": "*"
      }
    },
    "node_modules/@types/d3-force": {
      "version": "3.0.10",
      "resolved": "https://registry.npmjs.org/@types/d3-force/-/d3-force-3.0.10.tgz",
      "integrity": "sha512-ZYeSaCF3p73RdOKcjj+swRlZfnYpK1EbaDiYICEEp5Q6sUiqFaFQ9qgoshp5CzIyyb/yD09kD9o2zEltCexlgw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-format": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-format/-/d3-format-3.0.4.tgz",
      "integrity": "sha512-fALi2aI6shfg7vM5KiR1wNJnZ7r6UuggVqtDA+xiEdPZQwy/trcQaHnwShLuLdta2rTymCNpxYTiMZX/e09F4g==",
      "license": "MIT"
    },
    "node_modules/@types/d3-geo": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/@types/d3-geo/-/d3-geo-3.1.0.tgz",
      "integrity": "sha512-856sckF0oP/diXtS4jNsiQw/UuK5fQG8l/a9VVLeSouf1/PPbBE1i1W852zVwKwYCBkFJJB7nCFTbk6UMEXBOQ==",
      "license": "MIT",
      "dependencies": {
        "@types/geojson": "*"
      }
    },
    "node_modules/@types/d3-hierarchy": {
      "version": "3.1.7",
      "resolved": "https://registry.npmjs.org/@types/d3-hierarchy/-/d3-hierarchy-3.1.7.tgz",
      "integrity": "sha512-tJFtNoYBtRtkNysX1Xq4sxtjK8YgoWUNpIiUee0/jHGRwqvzYxkq0hGVbbOGSz+JgFxxRu4K8nb3YpG3CMARtg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-interpolate": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-interpolate/-/d3-interpolate-3.0.4.tgz",
      "integrity": "sha512-mgLPETlrpVV1YRJIglr4Ez47g7Yxjl1lj7YKsiMCb27VJH9W8NVM6Bb9d8kkpG/uAQS5AmbA48q2IAolKKo1MA==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-color": "*"
      }
    },
    "node_modules/@types/d3-path": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/@types/d3-path/-/d3-path-3.1.1.tgz",
      "integrity": "sha512-VMZBYyQvbGmWyWVea0EHs/BwLgxc+MKi1zLDCONksozI4YJMcTt8ZEuIR4Sb1MMTE8MMW49v0IwI5+b7RmfWlg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-polygon": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/@types/d3-polygon/-/d3-polygon-3.0.2.tgz",
      "integrity": "sha512-ZuWOtMaHCkN9xoeEMr1ubW2nGWsp4nIql+OPQRstu4ypeZ+zk3YKqQT0CXVe/PYqrKpZAi+J9mTs05TKwjXSRA==",
      "license": "MIT"
    },
    "node_modules/@types/d3-quadtree": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-quadtree/-/d3-quadtree-3.0.6.tgz",
      "integrity": "sha512-oUzyO1/Zm6rsxKRHA1vH0NEDG58HrT5icx/azi9MF1TWdtttWl0UIUsjEQBBh+SIkrpd21ZjEv7ptxWys1ncsg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-random": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/@types/d3-random/-/d3-random-3.0.3.tgz",
      "integrity": "sha512-Imagg1vJ3y76Y2ea0871wpabqp613+8/r0mCLEBfdtqC7xMSfj9idOnmBYyMoULfHePJyxMAw3nWhJxzc+LFwQ==",
      "license": "MIT"
    },
    "node_modules/@types/d3-scale": {
      "version": "4.0.9",
      "resolved": "https://registry.npmjs.org/@types/d3-scale/-/d3-scale-4.0.9.tgz",
      "integrity": "sha512-dLmtwB8zkAeO/juAMfnV+sItKjlsw2lKdZVVy6LRr0cBmegxSABiLEpGVmSJJ8O08i4+sGR6qQtb6WtuwJdvVw==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-time": "*"
      }
    },
    "node_modules/@types/d3-scale-chromatic": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/@types/d3-scale-chromatic/-/d3-scale-chromatic-3.1.0.tgz",
      "integrity": "sha512-iWMJgwkK7yTRmWqRB5plb1kadXyQ5Sj8V/zYlFGMUBbIPKQScw+Dku9cAAMgJG+z5GYDoMjWGLVOvjghDEFnKQ==",
      "license": "MIT"
    },
    "node_modules/@types/d3-selection": {
      "version": "3.0.11",
      "resolved": "https://registry.npmjs.org/@types/d3-selection/-/d3-selection-3.0.11.tgz",
      "integrity": "sha512-bhAXu23DJWsrI45xafYpkQ4NtcKMwWnAC/vKrd2l+nxMFuvOT3XMYTIj2opv8vq8AO5Yh7Qac/nSeP/3zjTK0w==",
      "license": "MIT"
    },
    "node_modules/@types/d3-shape": {
      "version": "3.1.8",
      "resolved": "https://registry.npmjs.org/@types/d3-shape/-/d3-shape-3.1.8.tgz",
      "integrity": "sha512-lae0iWfcDeR7qt7rA88BNiqdvPS5pFVPpo5OfjElwNaT2yyekbM0C9vK+yqBqEmHr6lDkRnYNoTBYlAgJa7a4w==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-path": "*"
      }
    },
    "node_modules/@types/d3-time": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-time/-/d3-time-3.0.4.tgz",
      "integrity": "sha512-yuzZug1nkAAaBlBBikKZTgzCeA+k1uy4ZFwWANOfKw5z5LRhV0gNA7gNkKm7HoK+HRN0wX3EkxGk0fpbWhmB7g==",
      "license": "MIT"
    },
    "node_modules/@types/d3-time-format": {
      "version": "4.0.3",
      "resolved": "https://registry.npmjs.org/@types/d3-time-format/-/d3-time-format-4.0.3.tgz",
      "integrity": "sha512-5xg9rC+wWL8kdDj153qZcsJ0FWiFt0J5RB6LYUNZjwSnesfblqrI/bJ1wBdJ8OQfncgbJG5+2F+qfqnqyzYxyg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-timer": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/@types/d3-timer/-/d3-timer-3.0.2.tgz",
      "integrity": "sha512-Ps3T8E8dZDam6fUyNiMkekK3XUsaUEik+idO9/YjPtfj2qruF8tFBXS7XhtE4iIXBLxhmLjP3SXpLhVf21I9Lw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-transition": {
      "version": "3.0.9",
      "resolved": "https://registry.npmjs.org/@types/d3-transition/-/d3-transition-3.0.9.tgz",
      "integrity": "sha512-uZS5shfxzO3rGlu0cC3bjmMFKsXv+SmZZcgp0KD22ts4uGXp5EVYGzu/0YdwZeKmddhcAccYtREJKkPfXkZuCg==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-zoom": {
      "version": "3.0.8",
      "resolved": "https://registry.npmjs.org/@types/d3-zoom/-/d3-zoom-3.0.8.tgz",
      "integrity": "sha512-iqMC4/YlFCSlO8+2Ii1GGGliCAY4XdeG748w5vQUbevlbDu0zSjH/+jojorQVBK/se0j6DUFNPBGSqD3YWYnDw==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-interpolate": "*",
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/estree": {
      "version": "1.0.8",
      "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.8.tgz",
      "integrity": "sha512-dWHzHa2WqEXI/O1E9OjrocMTKJl2mSrEolh1Iomrv6U+JuNwaHXsXx9bLu5gG7BUWFIN0skIQJQ/L1rIex4X6w==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@types/geojson": {
      "version": "7946.0.16",
      "resolved": "https://registry.npmjs.org/@types/geojson/-/geojson-7946.0.16.tgz",
      "integrity": "sha512-6C8nqWur3j98U6+lXDfTUWIfgvZU+EumvpHKcYjujKH7woYyLj2sUmff0tRhrqM7BohUw7Pz3ZB1jj2gW9Fvmg==",
      "license": "MIT"
    },
    "node_modules/@types/prop-types": {
      "version": "15.7.15",
      "resolved": "https://registry.npmjs.org/@types/prop-types/-/prop-types-15.7.15.tgz",
      "integrity": "sha512-F6bEyamV9jKGAFBEmlQnesRPGOQqS2+Uwi0Em15xenOxHaf2hv6L8YCVn3rPdPJOiJfPiCnLIRyvwVaqMY3MIw==",
      "devOptional": true,
      "license": "MIT"
    },
    "node_modules/@types/react": {
      "version": "18.3.29",
      "resolved": "https://registry.npmjs.org/@types/react/-/react-18.3.29.tgz",
      "integrity": "sha512-ch0qJdr2JY0r04NXSprbK6TXOgnaJ1Tz23fm5W+z0/CBah6BSBc3n96h7K9GOtwh0HrilNWHIBzE1Ko4Dcw/Wg==",
      "devOptional": true,
      "license": "MIT",
      "dependencies": {
        "@types/prop-types": "*",
        "csstype": "^3.2.2"
      }
    },
    "node_modules/@types/react-dom": {
      "version": "18.3.7",
      "resolved": "https://registry.npmjs.org/@types/react-dom/-/react-dom-18.3.7.tgz",
      "integrity": "sha512-MEe3UeoENYVFXzoXEWsvcpg6ZvlrFNlOQ7EOsvhI3CfAXwzPfO8Qwuxd40nepsYKqyyVQnTdEfv68q91yLcKrQ==",
      "dev": true,
      "license": "MIT",
      "peerDependencies": {
        "@types/react": "^18.0.0"
      }
    },
    "node_modules/@types/trusted-types": {
      "version": "2.0.7",
      "resolved": "https://registry.npmjs.org/@types/trusted-types/-/trusted-types-2.0.7.tgz",
      "integrity": "sha512-ScaPdn1dQczgbl0QFTeTOmVHFULt394XJgOQNoyVhZ6r2vLnMLJfBPd53SB52T/3G36VI1/g2MZaX0cwDuXsfw==",
      "license": "MIT",
      "optional": true,
      "peer": true
    },
    "node_modules/@vitejs/plugin-react": {
      "version": "4.7.0",
      "resolved": "https://registry.npmjs.org/@vitejs/plugin-react/-/plugin-react-4.7.0.tgz",
      "integrity": "sha512-gUu9hwfWvvEDBBmgtAowQCojwZmJ5mcLn3aufeCsitijs3+f2NsrPtlAWIR6OPiqljl96GVCUbLe0HyqIpVaoA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/core": "^7.28.0",
        "@babel/plugin-transform-react-jsx-self": "^7.27.1",
        "@babel/plugin-transform-react-jsx-source": "^7.27.1",
        "@rolldown/pluginutils": "1.0.0-beta.27",
        "@types/babel__core": "^7.20.5",
        "react-refresh": "^0.17.0"
      },
      "engines": {
        "node": "^14.18.0 || >=16.0.0"
      },
      "peerDependencies": {
        "vite": "^4.2.0 || ^5.0.0 || ^6.0.0 || ^7.0.0"
      }
    },
    "node_modules/agent-base": {
      "version": "6.0.2",
      "resolved": "https://registry.npmjs.org/agent-base/-/agent-base-6.0.2.tgz",
      "integrity": "sha512-RZNwNclF7+MS/8bDg70amg32dyeZGZxiDuQmZxKLAlQjr3jGyLx+4Kkk58UO7D2QdgFIQCovuSuZESne6RG6XQ==",
      "license": "MIT",
      "dependencies": {
        "debug": "4"
      },
      "engines": {
        "node": ">= 6.0.0"
      }
    },
    "node_modules/any-promise": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/any-promise/-/any-promise-1.3.0.tgz",
      "integrity": "sha512-7UvmKalWRt1wgjL1RrGxoSJW/0QZFIegpeGvZG9kjp8vrRu55XTHbwnqq2GpXm9uLbcuhxm3IqX9OB4MZR1b2A==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/anymatch": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/anymatch/-/anymatch-3.1.3.tgz",
      "integrity": "sha512-KMReFUr0B4t+D+OBkjR3KYqvocp2XaSzO55UcB6mgQMd3KbcE+mWTyvVV7D/zsdEbNnV6acZUutkiHQXvTr1Rw==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "normalize-path": "^3.0.0",
        "picomatch": "^2.0.4"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/arg": {
      "version": "5.0.2",
      "resolved": "https://registry.npmjs.org/arg/-/arg-5.0.2.tgz",
      "integrity": "sha512-PYjyFOLKQ9y57JvQ6QLo8dAgNqswh8M1RMJYdQduT6xbWSgK36P/Z/v+p888pM69jMMfS8Xd8F6I1kQ/I9HUGg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/argparse": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/argparse/-/argparse-2.0.1.tgz",
      "integrity": "sha512-8+9WqebbFzpX9OR+Wa6O29asIogeRMzcGtAINdpMHHyAg10f05aSFVBbcEqGf/PXw1EjAZ+q2/bEBg3DvurK3Q==",
      "license": "Python-2.0"
    },
    "node_modules/asynckit": {
      "version": "0.4.0",
      "resolved": "https://registry.npmjs.org/asynckit/-/asynckit-0.4.0.tgz",
      "integrity": "sha512-Oei9OH4tRh0YqU3GxhX79dM/mwVgvbZJaSNaRk+bshkj0S5cfHcgYakreBjrHwatXKbz+IoIdYLxrKim2MjW0Q==",
      "license": "MIT"
    },
    "node_modules/autoprefixer": {
      "version": "10.5.0",
      "resolved": "https://registry.npmjs.org/autoprefixer/-/autoprefixer-10.5.0.tgz",
      "integrity": "sha512-FMhOoZV4+qR6aTUALKX2rEqGG+oyATvwBt9IIzVR5rMa2HRWPkxf+P+PAJLD1I/H5/II+HuZcBJYEFBpq39ong==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/autoprefixer"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "browserslist": "^4.28.2",
        "caniuse-lite": "^1.0.30001787",
        "fraction.js": "^5.3.4",
        "picocolors": "^1.1.1",
        "postcss-value-parser": "^4.2.0"
      },
      "bin": {
        "autoprefixer": "bin/autoprefixer"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/axios": {
      "version": "1.16.1",
      "resolved": "https://registry.npmjs.org/axios/-/axios-1.16.1.tgz",
      "integrity": "sha512-caYkukvroVPO8KrzuJEb50Hm07KwfBZPEC3VeFHTsqWHvKTsy54hjJz9BS/cdaypROE2rH6xvm9mHX4fgWkr3A==",
      "license": "MIT",
      "dependencies": {
        "follow-redirects": "^1.16.0",
        "form-data": "^4.0.5",
        "https-proxy-agent": "^5.0.1",
        "proxy-from-env": "^2.1.0"
      }
    },
    "node_modules/baseline-browser-mapping": {
      "version": "2.10.31",
      "resolved": "https://registry.npmjs.org/baseline-browser-mapping/-/baseline-browser-mapping-2.10.31.tgz",
      "integrity": "sha512-MujYO3eP72uvmSE0i4wltsodRfIpZATP3jvzRNRGGxgzId7aVocVJJV3nf01qnzzKFGxQVC9bpWxl5cjxTr/7Q==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "baseline-browser-mapping": "dist/cli.cjs"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/binary-extensions": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/binary-extensions/-/binary-extensions-2.3.0.tgz",
      "integrity": "sha512-Ceh+7ox5qe7LJuLHoY0feh3pHuUDHAcRUeyL2VYghZwfpkNIy/+8Ocg0a3UuSoYzavmylwuLWQOf3hl0jjMMIw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=8"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/braces": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/braces/-/braces-3.0.3.tgz",
      "integrity": "sha512-yQbXgO/OSZVD2IsiLlro+7Hf6Q18EJrKSEsdoMzKePKXct3gvD8oLcOQdIzGupr5Fj+EDe8gO/lxc1BzfMpxvA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "fill-range": "^7.1.1"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/browserslist": {
      "version": "4.28.2",
      "resolved": "https://registry.npmjs.org/browserslist/-/browserslist-4.28.2.tgz",
      "integrity": "sha512-48xSriZYYg+8qXna9kwqjIVzuQxi+KYWp2+5nCYnYKPTr0LvD89Jqk2Or5ogxz0NUMfIjhh2lIUX/LyX9B4oIg==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/browserslist"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "baseline-browser-mapping": "^2.10.12",
        "caniuse-lite": "^1.0.30001782",
        "electron-to-chromium": "^1.5.328",
        "node-releases": "^2.0.36",
        "update-browserslist-db": "^1.2.3"
      },
      "bin": {
        "browserslist": "cli.js"
      },
      "engines": {
        "node": "^6 || ^7 || ^8 || ^9 || ^10 || ^11 || ^12 || >=13.7"
      }
    },
    "node_modules/call-bind-apply-helpers": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/call-bind-apply-helpers/-/call-bind-apply-helpers-1.0.2.tgz",
      "integrity": "sha512-Sp1ablJ0ivDkSzjcaJdxEunN5/XvksFJ2sMBFfq6x0ryhQV/2b/KwFe21cMpmHtPOSij8K99/wSfoEuTObmuMQ==",
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0",
        "function-bind": "^1.1.2"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/camelcase-css": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/camelcase-css/-/camelcase-css-2.0.1.tgz",
      "integrity": "sha512-QOSvevhslijgYwRx6Rv7zKdMF8lbRmx+uQGx2+vDc+KI/eBnsy9kit5aj23AgGu3pa4t9AgwbnXWqS+iOY+2aA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/caniuse-lite": {
      "version": "1.0.30001793",
      "resolved": "https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001793.tgz",
      "integrity": "sha512-iwSsYWaCOoh26cV8NwNRViHlrfUvYsHDfRVcbtmw0Kg6PJIZZXwMkj1442FYLBGkeUf1juAsU3DTfxW579mrPA==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/caniuse-lite"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "CC-BY-4.0"
    },
    "node_modules/chokidar": {
      "version": "3.6.0",
      "resolved": "https://registry.npmjs.org/chokidar/-/chokidar-3.6.0.tgz",
      "integrity": "sha512-7VT13fmjotKpGipCW9JEQAusEPE+Ei8nl6/g4FBAmIm0GOOLMua9NDDo/DWp0ZAxCr3cPq5ZpBqmPAQgDda2Pw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "anymatch": "~3.1.2",
        "braces": "~3.0.2",
        "glob-parent": "~5.1.2",
        "is-binary-path": "~2.1.0",
        "is-glob": "~4.0.1",
        "normalize-path": "~3.0.0",
        "readdirp": "~3.6.0"
      },
      "engines": {
        "node": ">= 8.10.0"
      },
      "funding": {
        "url": "https://paulmillr.com/funding/"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/chokidar/node_modules/glob-parent": {
      "version": "5.1.2",
      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz",
      "integrity": "sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "is-glob": "^4.0.1"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/classcat": {
      "version": "5.0.5",
      "resolved": "https://registry.npmjs.org/classcat/-/classcat-5.0.5.tgz",
      "integrity": "sha512-JhZUT7JFcQy/EzW605k/ktHtncoo9vnyW/2GspNYwFlN1C/WmjuV/xtS04e9SOkL2sTdw0VAZ2UGCcQ9lR6p6w==",
      "license": "MIT"
    },
    "node_modules/clsx": {
      "version": "2.1.1",
      "resolved": "https://registry.npmjs.org/clsx/-/clsx-2.1.1.tgz",
      "integrity": "sha512-eYm0QWBtUrBWZWG0d386OGAw16Z995PiOVo2B7bjWSbHedGl5e0ZWaq65kOGgUSNesEIDkB9ISbTg/JK9dhCZA==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/combined-stream": {
      "version": "1.0.8",
      "resolved": "https://registry.npmjs.org/combined-stream/-/combined-stream-1.0.8.tgz",
      "integrity": "sha512-FQN4MRfuJeHf7cBbBMJFXhKSDq+2kAArBlmRBvcvFE5BB1HZKXtSFASDhdlz9zOYwxh8lDdnvmMOe/+5cdoEdg==",
      "license": "MIT",
      "dependencies": {
        "delayed-stream": "~1.0.0"
      },
      "engines": {
        "node": ">= 0.8"
      }
    },
    "node_modules/commander": {
      "version": "4.1.1",
      "resolved": "https://registry.npmjs.org/commander/-/commander-4.1.1.tgz",
      "integrity": "sha512-NOKm8xhkzAjzFx8B2v5OAHT+u5pRQc2UCa2Vq9jYL/31o2wi9mxBA7LIFs3sV5VSC49z6pEhfbMULvShKj26WA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/convert-source-map": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/convert-source-map/-/convert-source-map-2.0.0.tgz",
      "integrity": "sha512-Kvp459HrV2FEJ1CAsi1Ku+MY3kasH19TFykTz2xWmMeq6bk2NU3XXvfJ+Q61m0xktWwt+1HSYf3JZsTms3aRJg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/cssesc": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/cssesc/-/cssesc-3.0.0.tgz",
      "integrity": "sha512-/Tb/JcjK111nNScGob5MNtsntNM1aCNUDipB/TkwZFhyDrrE47SOx/18wF2bbjgc3ZzCSKW1T5nt5EbFoAz/Vg==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "cssesc": "bin/cssesc"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/csstype": {
      "version": "3.2.3",
      "resolved": "https://registry.npmjs.org/csstype/-/csstype-3.2.3.tgz",
      "integrity": "sha512-z1HGKcYy2xA8AGQfwrn0PAy+PB7X/GSj3UVJW9qKyn43xWa+gl5nXmU4qqLMRzWVLFC8KusUX8T/0kCiOYpAIQ==",
      "devOptional": true,
      "license": "MIT"
    },
    "node_modules/d3-color": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/d3-color/-/d3-color-3.1.0.tgz",
      "integrity": "sha512-zg/chbXyeBtMQ1LbD/WSoW2DpC3I0mpmPdW+ynRTj/x2DAWYrIY7qeZIHidozwV24m4iavr15lNwIwLxRmOxhA==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-dispatch": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-dispatch/-/d3-dispatch-3.0.1.tgz",
      "integrity": "sha512-rzUyPU/S7rwUflMyLc1ETDeBj0NRuHKKAcvukozwhshr6g6c5d8zh4c2gQjY2bZ0dXeGLWc1PF174P2tVvKhfg==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-drag": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/d3-drag/-/d3-drag-3.0.0.tgz",
      "integrity": "sha512-pWbUJLdETVA8lQNJecMxoXfH6x+mO2UQo8rSmZ+QqxcbyA3hfeprFgIT//HW2nlHChWeIIMwS2Fq+gEARkhTkg==",
      "license": "ISC",
      "dependencies": {
        "d3-dispatch": "1 - 3",
        "d3-selection": "3"
      },
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-ease": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-ease/-/d3-ease-3.0.1.tgz",
      "integrity": "sha512-wR/XK3D3XcLIZwpbvQwQ5fK+8Ykds1ip7A2Txe0yxncXSdq1L9skcG7blcedkOX+ZcgxGAmLX1FrRGbADwzi0w==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-interpolate": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-interpolate/-/d3-interpolate-3.0.1.tgz",
      "integrity": "sha512-3bYs1rOD33uo8aqJfKP3JWPAibgw8Zm2+L9vBKEHJ2Rg+viTR7o5Mmv5mZcieN+FRYaAOWX5SJATX6k1PWz72g==",
      "license": "ISC",
      "dependencies": {
        "d3-color": "1 - 3"
      },
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-selection": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/d3-selection/-/d3-selection-3.0.0.tgz",
      "integrity": "sha512-fmTRWbNMmsmWq6xJV8D19U/gw/bwrHfNXxrIN+HfZgnzqTHp9jOmKMhsTUjXOJnZOdZY9Q28y4yebKzqDKlxlQ==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-timer": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-timer/-/d3-timer-3.0.1.tgz",
      "integrity": "sha512-ndfJ/JxxMd3nw31uyKoY2naivF+r29V+Lc0svZxe1JvvIRmi8hUsrMvdOwgS1o6uBHmiz91geQ0ylPP0aj1VUA==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-transition": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-transition/-/d3-transition-3.0.1.tgz",
      "integrity": "sha512-ApKvfjsSR6tg06xrL434C0WydLr7JewBB3V+/39RMHsaXTOG0zmt/OAXeng5M5LBm0ojmxJrpomQVZ1aPvBL4w==",
      "license": "ISC",
      "dependencies": {
        "d3-color": "1 - 3",
        "d3-dispatch": "1 - 3",
        "d3-ease": "1 - 3",
        "d3-interpolate": "1 - 3",
        "d3-timer": "1 - 3"
      },
      "engines": {
        "node": ">=12"
      },
      "peerDependencies": {
        "d3-selection": "2 - 3"
      }
    },
    "node_modules/d3-zoom": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/d3-zoom/-/d3-zoom-3.0.0.tgz",
      "integrity": "sha512-b8AmV3kfQaqWAuacbPuNbL6vahnOJflOhexLzMMNLga62+/nh0JzvJ0aO/5a5MVgUFGS7Hu1P9P03o3fJkDCyw==",
      "license": "ISC",
      "dependencies": {
        "d3-dispatch": "1 - 3",
        "d3-drag": "2 - 3",
        "d3-interpolate": "1 - 3",
        "d3-selection": "2 - 3",
        "d3-transition": "2 - 3"
      },
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/debug": {
      "version": "4.4.3",
      "resolved": "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
      "integrity": "sha512-RGwwWnwQvkVfavKVt22FGLw+xYSdzARwm0ru6DhTVA3umU5hZc28V3kO4stgYryrTlLpuvgI9GiijltAjNbcqA==",
      "license": "MIT",
      "dependencies": {
        "ms": "^2.1.3"
      },
      "engines": {
        "node": ">=6.0"
      },
      "peerDependenciesMeta": {
        "supports-color": {
          "optional": true
        }
      }
    },
    "node_modules/delayed-stream": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/delayed-stream/-/delayed-stream-1.0.0.tgz",
      "integrity": "sha512-ZySD7Nf91aLB0RxL4KGrKHBXl7Eds1DAmEdcoVawXnLD7SDhpNgtuII2aAkg7a7QS41jxPSZ17p4VdGnMHk3MQ==",
      "license": "MIT",
      "engines": {
        "node": ">=0.4.0"
      }
    },
    "node_modules/didyoumean": {
      "version": "1.2.2",
      "resolved": "https://registry.npmjs.org/didyoumean/-/didyoumean-1.2.2.tgz",
      "integrity": "sha512-gxtyfqMg7GKyhQmb056K7M3xszy/myH8w+B4RT+QXBQsvAOdc3XymqDDPHx1BgPgsdAA5SIifona89YtRATDzw==",
      "dev": true,
      "license": "Apache-2.0"
    },
    "node_modules/dlv": {
      "version": "1.1.3",
      "resolved": "https://registry.npmjs.org/dlv/-/dlv-1.1.3.tgz",
      "integrity": "sha512-+HlytyjlPKnIG8XuRG8WvmBP8xs8P71y+SKKS6ZXWoEgLuePxtDoUEiH7WkdePWrQ5JBpE6aoVqfZfJUQkjXwA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/dompurify": {
      "version": "3.2.7",
      "resolved": "https://registry.npmjs.org/dompurify/-/dompurify-3.2.7.tgz",
      "integrity": "sha512-WhL/YuveyGXJaerVlMYGWhvQswa7myDG17P7Vu65EWC05o8vfeNbvNf4d/BOvH99+ZW+LlQsc1GDKMa1vNK6dw==",
      "license": "(MPL-2.0 OR Apache-2.0)",
      "peer": true,
      "optionalDependencies": {
        "@types/trusted-types": "^2.0.7"
      }
    },
    "node_modules/dunder-proto": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/dunder-proto/-/dunder-proto-1.0.1.tgz",
      "integrity": "sha512-KIN/nDJBQRcXw0MLVhZE9iQHmG68qAVIBg9CqmUYjmQIhgij9U5MFvrqkUL5FbtyyzZuOeOt0zdeRe4UY7ct+A==",
      "license": "MIT",
      "dependencies": {
        "call-bind-apply-helpers": "^1.0.1",
        "es-errors": "^1.3.0",
        "gopd": "^1.2.0"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/electron-to-chromium": {
      "version": "1.5.360",
      "resolved": "https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.5.360.tgz",
      "integrity": "sha512-GkcBt6YYAw9SxFWn+xVar4cLVGlXVuswwtRLBozi2zp0GjXs4ZnOrqV4zbXzg35n7w81hCkyJNYicgXlVHAmBA==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/es-define-property": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/es-define-property/-/es-define-property-1.0.1.tgz",
      "integrity": "sha512-e3nRfgfUZ4rNGL232gUgX06QNyyez04KdjFrF+LTRoOXmrOgFKDg4BCdsjW8EnT69eqdYGmRpJwiPVYNrCaW3g==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/es-errors": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/es-errors/-/es-errors-1.3.0.tgz",
      "integrity": "sha512-Zf5H2Kxt2xjTvbJvP2ZWLEICxA6j+hAmMzIlypy4xcBg1vKVnx89Wy0GbS+kf5cwCVFFzdCFh2XSCFNULS6csw==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/es-object-atoms": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/es-object-atoms/-/es-object-atoms-1.1.1.tgz",
      "integrity": "sha512-FGgH2h8zKNim9ljj7dankFPcICIK9Cp5bm+c2gQSYePhpaG5+esrLODihIorn+Pe6FGJzWhXQotPv73jTaldXA==",
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/es-set-tostringtag": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/es-set-tostringtag/-/es-set-tostringtag-2.1.0.tgz",
      "integrity": "sha512-j6vWzfrGVfyXxge+O0x5sh6cvxAog0a/4Rdd2K36zCMV5eJ+/+tOAngRO8cODMNWbVRdVlmGZQL2YS3yR8bIUA==",
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0",
        "get-intrinsic": "^1.2.6",
        "has-tostringtag": "^1.0.2",
        "hasown": "^2.0.2"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/esbuild": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.21.5.tgz",
      "integrity": "sha512-mg3OPMV4hXywwpoDxu3Qda5xCKQi+vCTZq8S9J/EpkhB2HzKXq4SNFZE3+NK93JYxc8VMSep+lOUSC/RVKaBqw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "bin": {
        "esbuild": "bin/esbuild"
      },
      "engines": {
        "node": ">=12"
      },
      "optionalDependencies": {
        "@esbuild/aix-ppc64": "0.21.5",
        "@esbuild/android-arm": "0.21.5",
        "@esbuild/android-arm64": "0.21.5",
        "@esbuild/android-x64": "0.21.5",
        "@esbuild/darwin-arm64": "0.21.5",
        "@esbuild/darwin-x64": "0.21.5",
        "@esbuild/freebsd-arm64": "0.21.5",
        "@esbuild/freebsd-x64": "0.21.5",
        "@esbuild/linux-arm": "0.21.5",
        "@esbuild/linux-arm64": "0.21.5",
        "@esbuild/linux-ia32": "0.21.5",
        "@esbuild/linux-loong64": "0.21.5",
        "@esbuild/linux-mips64el": "0.21.5",
        "@esbuild/linux-ppc64": "0.21.5",
        "@esbuild/linux-riscv64": "0.21.5",
        "@esbuild/linux-s390x": "0.21.5",
        "@esbuild/linux-x64": "0.21.5",
        "@esbuild/netbsd-x64": "0.21.5",
        "@esbuild/openbsd-x64": "0.21.5",
        "@esbuild/sunos-x64": "0.21.5",
        "@esbuild/win32-arm64": "0.21.5",
        "@esbuild/win32-ia32": "0.21.5",
        "@esbuild/win32-x64": "0.21.5"
      }
    },
    "node_modules/escalade": {
      "version": "3.2.0",
      "resolved": "https://registry.npmjs.org/escalade/-/escalade-3.2.0.tgz",
      "integrity": "sha512-WUj2qlxaQtO4g6Pq5c29GTcWGDyd8itL8zTlipgECz3JesAiiOKotd8JU6otB3PACgG6xkJUyVhboMS+bje/jA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/fast-glob": {
      "version": "3.3.3",
      "resolved": "https://registry.npmjs.org/fast-glob/-/fast-glob-3.3.3.tgz",
      "integrity": "sha512-7MptL8U0cqcFdzIzwOTHoilX9x5BrNqye7Z/LuC7kCMRio1EMSyqRK3BEAUD7sXRq4iT4AzTVuZdhgQ2TCvYLg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@nodelib/fs.stat": "^2.0.2",
        "@nodelib/fs.walk": "^1.2.3",
        "glob-parent": "^5.1.2",
        "merge2": "^1.3.0",
        "micromatch": "^4.0.8"
      },
      "engines": {
        "node": ">=8.6.0"
      }
    },
    "node_modules/fast-glob/node_modules/glob-parent": {
      "version": "5.1.2",
      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz",
      "integrity": "sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "is-glob": "^4.0.1"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/fastq": {
      "version": "1.20.1",
      "resolved": "https://registry.npmjs.org/fastq/-/fastq-1.20.1.tgz",
      "integrity": "sha512-GGToxJ/w1x32s/D2EKND7kTil4n8OVk/9mycTc4VDza13lOvpUZTGX3mFSCtV9ksdGBVzvsyAVLM6mHFThxXxw==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "reusify": "^1.0.4"
      }
    },
    "node_modules/fill-range": {
      "version": "7.1.1",
      "resolved": "https://registry.npmjs.org/fill-range/-/fill-range-7.1.1.tgz",
      "integrity": "sha512-YsGpe3WHLK8ZYi4tWDg2Jy3ebRz2rXowDxnld4bkQB00cc/1Zw9AWnC0i9ztDJitivtQvaI9KaLyKrc+hBW0yg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "to-regex-range": "^5.0.1"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/follow-redirects": {
      "version": "1.16.0",
      "resolved": "https://registry.npmjs.org/follow-redirects/-/follow-redirects-1.16.0.tgz",
      "integrity": "sha512-y5rN/uOsadFT/JfYwhxRS5R7Qce+g3zG97+JrtFZlC9klX/W5hD7iiLzScI4nZqUS7DNUdhPgw4xI8W2LuXlUw==",
      "funding": [
        {
          "type": "individual",
          "url": "https://github.com/sponsors/RubenVerborgh"
        }
      ],
      "license": "MIT",
      "engines": {
        "node": ">=4.0"
      },
      "peerDependenciesMeta": {
        "debug": {
          "optional": true
        }
      }
    },
    "node_modules/form-data": {
      "version": "4.0.5",
      "resolved": "https://registry.npmjs.org/form-data/-/form-data-4.0.5.tgz",
      "integrity": "sha512-8RipRLol37bNs2bhoV67fiTEvdTrbMUYcFTiy3+wuuOnUog2QBHCZWXDRijWQfAkhBj2Uf5UnVaiWwA5vdd82w==",
      "license": "MIT",
      "dependencies": {
        "asynckit": "^0.4.0",
        "combined-stream": "^1.0.8",
        "es-set-tostringtag": "^2.1.0",
        "hasown": "^2.0.2",
        "mime-types": "^2.1.12"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/fraction.js": {
      "version": "5.3.4",
      "resolved": "https://registry.npmjs.org/fraction.js/-/fraction.js-5.3.4.tgz",
      "integrity": "sha512-1X1NTtiJphryn/uLQz3whtY6jK3fTqoE3ohKs0tT+Ujr1W59oopxmoEh7Lu5p6vBaPbgoM0bzveAW4Qi5RyWDQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": "*"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/rawify"
      }
    },
    "node_modules/fsevents": {
      "version": "2.3.3",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
      "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/function-bind": {
      "version": "1.1.2",
      "resolved": "https://registry.npmjs.org/function-bind/-/function-bind-1.1.2.tgz",
      "integrity": "sha512-7XHNxH7qX9xG5mIwxkhumTox/MIRNcOgDrxWsMt2pAr23WHp6MrRlN7FBSFpCpr+oVO0F744iUgR82nJMfG2SA==",
      "license": "MIT",
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/gensync": {
      "version": "1.0.0-beta.2",
      "resolved": "https://registry.npmjs.org/gensync/-/gensync-1.0.0-beta.2.tgz",
      "integrity": "sha512-3hN7NaskYvMDLQY55gnW3NQ+mesEAepTqlg+VEbj7zzqEMBVNhzcGYYeqFo/TlYz6eQiFcp1HcsCZO+nGgS8zg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/get-intrinsic": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/get-intrinsic/-/get-intrinsic-1.3.0.tgz",
      "integrity": "sha512-9fSjSaos/fRIVIp+xSJlE6lfwhES7LNtKaCBIamHsjr2na1BiABJPo0mOjjz8GJDURarmCPGqaiVg5mfjb98CQ==",
      "license": "MIT",
      "dependencies": {
        "call-bind-apply-helpers": "^1.0.2",
        "es-define-property": "^1.0.1",
        "es-errors": "^1.3.0",
        "es-object-atoms": "^1.1.1",
        "function-bind": "^1.1.2",
        "get-proto": "^1.0.1",
        "gopd": "^1.2.0",
        "has-symbols": "^1.1.0",
        "hasown": "^2.0.2",
        "math-intrinsics": "^1.1.0"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/get-proto": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/get-proto/-/get-proto-1.0.1.tgz",
      "integrity": "sha512-sTSfBjoXBp89JvIKIefqw7U2CCebsc74kiY6awiGogKtoSGbgjYE/G/+l9sF3MWFPNc9IcoOC4ODfKHfxFmp0g==",
      "license": "MIT",
      "dependencies": {
        "dunder-proto": "^1.0.1",
        "es-object-atoms": "^1.0.0"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/glob-parent": {
      "version": "6.0.2",
      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-6.0.2.tgz",
      "integrity": "sha512-XxwI8EOhVQgWp6iDL+3b0r86f4d6AX6zSU55HfB4ydCEuXLXc5FcYeOu+nnGftS4TEju/11rt4KJPTMgbfmv4A==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "is-glob": "^4.0.3"
      },
      "engines": {
        "node": ">=10.13.0"
      }
    },
    "node_modules/gopd": {
      "version": "1.2.0",
      "resolved": "https://registry.npmjs.org/gopd/-/gopd-1.2.0.tgz",
      "integrity": "sha512-ZUKRh6/kUFoAiTAtTYPZJ3hw9wNxx+BIBOijnlG9PnrJsCcSjs1wyyD6vJpaYtgnzDrKYRSqf3OO6Rfa93xsRg==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/has-symbols": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/has-symbols/-/has-symbols-1.1.0.tgz",
      "integrity": "sha512-1cDNdwJ2Jaohmb3sg4OmKaMBwuC48sYni5HUw2DvsC8LjGTLK9h+eb1X6RyuOHe4hT0ULCW68iomhjUoKUqlPQ==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/has-tostringtag": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/has-tostringtag/-/has-tostringtag-1.0.2.tgz",
      "integrity": "sha512-NqADB8VjPFLM2V0VvHUewwwsw0ZWBaIdgo+ieHtK3hasLz4qeCRjYcqfB6AQrBggRKppKF8L52/VqdVsO47Dlw==",
      "license": "MIT",
      "dependencies": {
        "has-symbols": "^1.0.3"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/hasown": {
      "version": "2.0.3",
      "resolved": "https://registry.npmjs.org/hasown/-/hasown-2.0.3.tgz",
      "integrity": "sha512-ej4AhfhfL2Q2zpMmLo7U1Uv9+PyhIZpgQLGT1F9miIGmiCJIoCgSmczFdrc97mWT4kVY72KA+WnnhJ5pghSvSg==",
      "license": "MIT",
      "dependencies": {
        "function-bind": "^1.1.2"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/https-proxy-agent": {
      "version": "5.0.1",
      "resolved": "https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-5.0.1.tgz",
      "integrity": "sha512-dFcAjpTQFgoLMzC2VwU+C/CbS7uRL0lWmxDITmqm7C+7F0Odmj6s9l6alZc6AELXhrnggM2CeWSXHGOdX2YtwA==",
      "license": "MIT",
      "dependencies": {
        "agent-base": "6",
        "debug": "4"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/is-binary-path": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/is-binary-path/-/is-binary-path-2.1.0.tgz",
      "integrity": "sha512-ZMERYes6pDydyuGidse7OsHxtbI7WVeUEozgR/g7rd0xUimYNlvZRE/K2MgZTjWy725IfelLeVcEM97mmtRGXw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "binary-extensions": "^2.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/is-core-module": {
      "version": "2.16.2",
      "resolved": "https://registry.npmjs.org/is-core-module/-/is-core-module-2.16.2.tgz",
      "integrity": "sha512-evOr8xfXKxE6qSR0hSXL2r3sd7ALj8+7jQEUvPYcm5sgZFdJ+AYzT6yNmJenvIYQBgIGwfwz08sL8zoL7yq2BA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "hasown": "^2.0.3"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/is-extglob": {
      "version": "2.1.1",
      "resolved": "https://registry.npmjs.org/is-extglob/-/is-extglob-2.1.1.tgz",
      "integrity": "sha512-SbKbANkN603Vi4jEZv49LeVJMn4yGwsbzZworEoyEiutsN3nJYdbO36zfhGJ6QEDpOZIFkDtnq5JRxmvl3jsoQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/is-glob": {
      "version": "4.0.3",
      "resolved": "https://registry.npmjs.org/is-glob/-/is-glob-4.0.3.tgz",
      "integrity": "sha512-xelSayHH36ZgE7ZWhli7pW34hNbNl8Ojv5KVmkJD4hBdD3th8Tfk9vYasLM+mXWOZhFkgZfxhLSnrwRr4elSSg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "is-extglob": "^2.1.1"
      },
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/is-number": {
      "version": "7.0.0",
      "resolved": "https://registry.npmjs.org/is-number/-/is-number-7.0.0.tgz",
      "integrity": "sha512-41Cifkg6e8TylSpdtTpeLVMqvSBEVzTttHvERD741+pnZ8ANv0004MRL43QKPDlK9cGvNp6NZWZUBlbGXYxxng==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.12.0"
      }
    },
    "node_modules/jiti": {
      "version": "1.21.7",
      "resolved": "https://registry.npmjs.org/jiti/-/jiti-1.21.7.tgz",
      "integrity": "sha512-/imKNG4EbWNrVjoNC/1H5/9GFy+tqjGBHCaSsN+P2RnPqjsLmv6UD3Ej+Kj8nBWaRAwyk7kK5ZUc+OEatnTR3A==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "jiti": "bin/jiti.js"
      }
    },
    "node_modules/js-tokens": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz",
      "integrity": "sha512-RdJUflcE3cUzKiMqQgsCu06FPu9UdIJO0beYbPhHN4k6apgJtifcoCtT9bcxOpYBtpD2kCM6Sbzg4CausW/PKQ==",
      "license": "MIT"
    },
    "node_modules/js-yaml": {
      "version": "4.1.1",
      "resolved": "https://registry.npmjs.org/js-yaml/-/js-yaml-4.1.1.tgz",
      "integrity": "sha512-qQKT4zQxXl8lLwBtHMWwaTcGfFOZviOJet3Oy/xmGk2gZH677CJM9EvtfdSkgWcATZhj/55JZ0rmy3myCT5lsA==",
      "license": "MIT",
      "dependencies": {
        "argparse": "^2.0.1"
      },
      "bin": {
        "js-yaml": "bin/js-yaml.js"
      }
    },
    "node_modules/jsesc": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/jsesc/-/jsesc-3.1.0.tgz",
      "integrity": "sha512-/sM3dO2FOzXjKQhJuo0Q173wf2KOo8t4I8vHy6lF9poUp7bKT0/NHE8fPX23PwfhnykfqnC2xRxOnVw5XuGIaA==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "jsesc": "bin/jsesc"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/json5": {
      "version": "2.2.3",
      "resolved": "https://registry.npmjs.org/json5/-/json5-2.2.3.tgz",
      "integrity": "sha512-XmOWe7eyHYH14cLdVPoyg+GOH3rYX++KpzrylJwSW98t3Nk+U8XOl8FWKOgwtzdb8lXGf6zYwDUzeHMWfxasyg==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "json5": "lib/cli.js"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/lilconfig": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/lilconfig/-/lilconfig-3.1.3.tgz",
      "integrity": "sha512-/vlFKAoH5Cgt3Ie+JLhRbwOsCQePABiU3tJ1egGvyQ+33R/vcwM2Zl2QR/LzjsBeItPt3oSVXapn+m4nQDvpzw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "url": "https://github.com/sponsors/antonk52"
      }
    },
    "node_modules/lines-and-columns": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/lines-and-columns/-/lines-and-columns-1.2.4.tgz",
      "integrity": "sha512-7ylylesZQ/PV29jhEDl3Ufjo6ZX7gCqJr5F7PKrqc93v7fzSymt1BpwEU8nAUXs8qzzvqhbjhK5QZg6Mt/HkBg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/loose-envify": {
      "version": "1.4.0",
      "resolved": "https://registry.npmjs.org/loose-envify/-/loose-envify-1.4.0.tgz",
      "integrity": "sha512-lyuxPGr/Wfhrlem2CL/UcnUc1zcqKAImBDzukY7Y5F/yQiNdko6+fRLevlw1HgMySw7f611UIY408EtxRSoK3Q==",
      "license": "MIT",
      "dependencies": {
        "js-tokens": "^3.0.0 || ^4.0.0"
      },
      "bin": {
        "loose-envify": "cli.js"
      }
    },
    "node_modules/lru-cache": {
      "version": "5.1.1",
      "resolved": "https://registry.npmjs.org/lru-cache/-/lru-cache-5.1.1.tgz",
      "integrity": "sha512-KpNARQA3Iwv+jTA0utUVVbrh+Jlrr1Fv0e56GGzAFOXN7dk/FviaDW8LHmK52DlcH4WP2n6gI8vN1aesBFgo9w==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "yallist": "^3.0.2"
      }
    },
    "node_modules/lucide-react": {
      "version": "0.453.0",
      "resolved": "https://registry.npmjs.org/lucide-react/-/lucide-react-0.453.0.tgz",
      "integrity": "sha512-kL+RGZCcJi9BvJtzg2kshO192Ddy9hv3ij+cPrVPWSRzgCWCVazoQJxOjAwgK53NomL07HB7GPHW120FimjNhQ==",
      "license": "ISC",
      "peerDependencies": {
        "react": "^16.5.1 || ^17.0.0 || ^18.0.0 || ^19.0.0-rc"
      }
    },
    "node_modules/marked": {
      "version": "14.0.0",
      "resolved": "https://registry.npmjs.org/marked/-/marked-14.0.0.tgz",
      "integrity": "sha512-uIj4+faQ+MgHgwUW1l2PsPglZLOLOT1uErt06dAPtx2kjteLAkbsd/0FiYg/MGS+i7ZKLb7w2WClxHkzOOuryQ==",
      "license": "MIT",
      "peer": true,
      "bin": {
        "marked": "bin/marked.js"
      },
      "engines": {
        "node": ">= 18"
      }
    },
    "node_modules/math-intrinsics": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/math-intrinsics/-/math-intrinsics-1.1.0.tgz",
      "integrity": "sha512-/IXtbwEk5HTPyEwyKX6hGkYXxM9nbj64B+ilVJnC/R6B0pH5G4V3b0pVbL7DBj4tkhBAppbQUlf6F6Xl9LHu1g==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/merge2": {
      "version": "1.4.1",
      "resolved": "https://registry.npmjs.org/merge2/-/merge2-1.4.1.tgz",
      "integrity": "sha512-8q7VEgMJW4J8tcfVPy8g09NcQwZdbwFEqhe/WZkoIzjn/3TGDwtOCYtXGxA3O8tPzpczCCDgv+P2P5y00ZJOOg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/micromatch": {
      "version": "4.0.8",
      "resolved": "https://registry.npmjs.org/micromatch/-/micromatch-4.0.8.tgz",
      "integrity": "sha512-PXwfBhYu0hBCPw8Dn0E+WDYb7af3dSLVWKi3HGv84IdF4TyFoC0ysxFd0Goxw7nSv4T/PzEJQxsYsEiFCKo2BA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "braces": "^3.0.3",
        "picomatch": "^2.3.1"
      },
      "engines": {
        "node": ">=8.6"
      }
    },
    "node_modules/mime-db": {
      "version": "1.52.0",
      "resolved": "https://registry.npmjs.org/mime-db/-/mime-db-1.52.0.tgz",
      "integrity": "sha512-sPU4uV7dYlvtWJxwwxHD0PuihVNiE7TyAbQ5SWxDCB9mUYvOgroQOwYQQOKPJ8CIbE+1ETVlOoK1UC2nU3gYvg==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.6"
      }
    },
    "node_modules/mime-types": {
      "version": "2.1.35",
      "resolved": "https://registry.npmjs.org/mime-types/-/mime-types-2.1.35.tgz",
      "integrity": "sha512-ZDY+bPm5zTTF+YpCrAU9nK0UgICYPT0QtT1NZWFv4s++TNkcgVaT0g6+4R2uI4MjQjzysHB1zxuWL50hzaeXiw==",
      "license": "MIT",
      "dependencies": {
        "mime-db": "1.52.0"
      },
      "engines": {
        "node": ">= 0.6"
      }
    },
    "node_modules/monaco-editor": {
      "version": "0.55.1",
      "resolved": "https://registry.npmjs.org/monaco-editor/-/monaco-editor-0.55.1.tgz",
      "integrity": "sha512-jz4x+TJNFHwHtwuV9vA9rMujcZRb0CEilTEwG2rRSpe/A7Jdkuj8xPKttCgOh+v/lkHy7HsZ64oj+q3xoAFl9A==",
      "license": "MIT",
      "peer": true,
      "dependencies": {
        "dompurify": "3.2.7",
        "marked": "14.0.0"
      }
    },
    "node_modules/ms": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA==",
      "license": "MIT"
    },
    "node_modules/mz": {
      "version": "2.7.0",
      "resolved": "https://registry.npmjs.org/mz/-/mz-2.7.0.tgz",
      "integrity": "sha512-z81GNO7nnYMEhrGh9LeymoE4+Yr0Wn5McHIZMK5cfQCl+NDX08sCZgUc9/6MHni9IWuFLm1Z3HTCXu2z9fN62Q==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "any-promise": "^1.0.0",
        "object-assign": "^4.0.1",
        "thenify-all": "^1.0.0"
      }
    },
    "node_modules/nanoid": {
      "version": "3.3.12",
      "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.12.tgz",
      "integrity": "sha512-ZB9RH/39qpq5Vu6Y+NmUaFhQR6pp+M2Xt76XBnEwDaGcVAqhlvxrl3B2bKS5D3NH3QR76v3aSrKaF/Kiy7lEtQ==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "bin": {
        "nanoid": "bin/nanoid.cjs"
      },
      "engines": {
        "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
      }
    },
    "node_modules/node-releases": {
      "version": "2.0.45",
      "resolved": "https://registry.npmjs.org/node-releases/-/node-releases-2.0.45.tgz",
      "integrity": "sha512-iIbHXV9eBB2nB0wa7oTsrrXq+qQt+9SIlx9AX3T96YgobtEQfis5n6TJ6vV+3QP8DwdriEAcGhARaFCu37peBg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/normalize-path": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/normalize-path/-/normalize-path-3.0.0.tgz",
      "integrity": "sha512-6eZs5Ls3WtCisHWp9S2GUy8dqkpGi4BVSz3GaqiE6ezub0512ESztXUwUB6C6IKbQkY2Pnb/mD4WYojCRwcwLA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/object-assign": {
      "version": "4.1.1",
      "resolved": "https://registry.npmjs.org/object-assign/-/object-assign-4.1.1.tgz",
      "integrity": "sha512-rJgTQnkUnH1sFw8yT6VSU3zD3sWmu6sZhIseY8VX+GRu3P6F7Fu+JNDoXfklElbLJSnc3FUQHVe4cU5hj+BcUg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/object-hash": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/object-hash/-/object-hash-3.0.0.tgz",
      "integrity": "sha512-RSn9F68PjH9HqtltsSnqYC1XXoWe9Bju5+213R98cNGttag9q9yAOTzdbsqvIa7aNm5WffBZFpWYr2aWrklWAw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/path-parse": {
      "version": "1.0.7",
      "resolved": "https://registry.npmjs.org/path-parse/-/path-parse-1.0.7.tgz",
      "integrity": "sha512-LDJzPVEEEPR+y48z93A0Ed0yXb8pAByGWo/k5YYdYgpY2/2EsOsksJrq7lOHxryrVOn1ejG6oAp8ahvOIQD8sw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/picocolors": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/picomatch": {
      "version": "2.3.2",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-2.3.2.tgz",
      "integrity": "sha512-V7+vQEJ06Z+c5tSye8S+nHUfI51xoXIXjHQ99cQtKUkQqqO1kO/KCJUfZXuB47h/YBlDhah2H3hdUGXn8ie0oA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=8.6"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/pify": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/pify/-/pify-2.3.0.tgz",
      "integrity": "sha512-udgsAY+fTnvv7kI7aaxbqwWNb0AHiB0qBO89PZKPkoTmGOgdbrHDKD+0B2X4uTfJ/FT1R09r9gTsjUjNJotuog==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/pirates": {
      "version": "4.0.7",
      "resolved": "https://registry.npmjs.org/pirates/-/pirates-4.0.7.tgz",
      "integrity": "sha512-TfySrs/5nm8fQJDcBDuUng3VOUKsd7S+zqvbOTiGXHfxX4wK31ard+hoNuvkicM/2YFzlpDgABOevKSsB4G/FA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/postcss": {
      "version": "8.5.15",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.15.tgz",
      "integrity": "sha512-FfR8sjd4em2T6fb3I2MwAJU7HWVMr9zba+enmQeeWFfCbm+UOC/0X4DS8XtpUTMwWMGbjKYP7xjfNekzyGmB3A==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "nanoid": "^3.3.12",
        "picocolors": "^1.1.1",
        "source-map-js": "^1.2.1"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/postcss-import": {
      "version": "15.1.0",
      "resolved": "https://registry.npmjs.org/postcss-import/-/postcss-import-15.1.0.tgz",
      "integrity": "sha512-hpr+J05B2FVYUAXHeK1YyI267J/dDDhMU6B6civm8hSY1jYJnBXxzKDKDswzJmtLHryrjhnDjqqp/49t8FALew==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "postcss-value-parser": "^4.0.0",
        "read-cache": "^1.0.0",
        "resolve": "^1.1.7"
      },
      "engines": {
        "node": ">=14.0.0"
      },
      "peerDependencies": {
        "postcss": "^8.0.0"
      }
    },
    "node_modules/postcss-js": {
      "version": "4.1.0",
      "resolved": "https://registry.npmjs.org/postcss-js/-/postcss-js-4.1.0.tgz",
      "integrity": "sha512-oIAOTqgIo7q2EOwbhb8UalYePMvYoIeRY2YKntdpFQXNosSu3vLrniGgmH9OKs/qAkfoj5oB3le/7mINW1LCfw==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "camelcase-css": "^2.0.1"
      },
      "engines": {
        "node": "^12 || ^14 || >= 16"
      },
      "peerDependencies": {
        "postcss": "^8.4.21"
      }
    },
    "node_modules/postcss-load-config": {
      "version": "6.0.1",
      "resolved": "https://registry.npmjs.org/postcss-load-config/-/postcss-load-config-6.0.1.tgz",
      "integrity": "sha512-oPtTM4oerL+UXmx+93ytZVN82RrlY/wPUV8IeDxFrzIjXOLF1pN+EmKPLbubvKHT2HC20xXsCAH2Z+CKV6Oz/g==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "lilconfig": "^3.1.1"
      },
      "engines": {
        "node": ">= 18"
      },
      "peerDependencies": {
        "jiti": ">=1.21.0",
        "postcss": ">=8.0.9",
        "tsx": "^4.8.1",
        "yaml": "^2.4.2"
      },
      "peerDependenciesMeta": {
        "jiti": {
          "optional": true
        },
        "postcss": {
          "optional": true
        },
        "tsx": {
          "optional": true
        },
        "yaml": {
          "optional": true
        }
      }
    },
    "node_modules/postcss-nested": {
      "version": "6.2.0",
      "resolved": "https://registry.npmjs.org/postcss-nested/-/postcss-nested-6.2.0.tgz",
      "integrity": "sha512-HQbt28KulC5AJzG+cZtj9kvKB93CFCdLvog1WFLf1D+xmMvPGlBstkpTEZfK5+AN9hfJocyBFCNiqyS48bpgzQ==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "postcss-selector-parser": "^6.1.1"
      },
      "engines": {
        "node": ">=12.0"
      },
      "peerDependencies": {
        "postcss": "^8.2.14"
      }
    },
    "node_modules/postcss-selector-parser": {
      "version": "6.1.2",
      "resolved": "https://registry.npmjs.org/postcss-selector-parser/-/postcss-selector-parser-6.1.2.tgz",
      "integrity": "sha512-Q8qQfPiZ+THO/3ZrOrO0cJJKfpYCagtMUkXbnEfmgUjwXg6z/WBeOyS9APBBPCTSiDV+s4SwQGu8yFsiMRIudg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "cssesc": "^3.0.0",
        "util-deprecate": "^1.0.2"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/postcss-value-parser": {
      "version": "4.2.0",
      "resolved": "https://registry.npmjs.org/postcss-value-parser/-/postcss-value-parser-4.2.0.tgz",
      "integrity": "sha512-1NNCs6uurfkVbeXG4S8JFT9t19m45ICnif8zWLd5oPSZ50QnwMfK+H3jv408d4jw/7Bttv5axS5IiHoLaVNHeQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/proxy-from-env": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/proxy-from-env/-/proxy-from-env-2.1.0.tgz",
      "integrity": "sha512-cJ+oHTW1VAEa8cJslgmUZrc+sjRKgAKl3Zyse6+PV38hZe/V6Z14TbCuXcan9F9ghlz4QrFr2c92TNF82UkYHA==",
      "license": "MIT",
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/queue-microtask": {
      "version": "1.2.3",
      "resolved": "https://registry.npmjs.org/queue-microtask/-/queue-microtask-1.2.3.tgz",
      "integrity": "sha512-NuaNSa6flKT5JaSYQzJok04JzTL1CA6aGhv5rfLW3PgqA+M2ChpZQnAC8h8i4ZFkBS8X5RqkDBHA7r4hej3K9A==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "MIT"
    },
    "node_modules/react": {
      "version": "18.3.1",
      "resolved": "https://registry.npmjs.org/react/-/react-18.3.1.tgz",
      "integrity": "sha512-wS+hAgJShR0KhEvPJArfuPVN1+Hz1t0Y6n5jLrGQbkb4urgPE/0Rve+1kMB1v/oWgHgm4WIcV+i7F2pTVj+2iQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      },
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/react-dom": {
      "version": "18.3.1",
      "resolved": "https://registry.npmjs.org/react-dom/-/react-dom-18.3.1.tgz",
      "integrity": "sha512-5m4nQKp+rZRb09LNH59GM4BxTh9251/ylbKIbpe7TpGxfJ+9kv6BLkLBXIjjspbgbnIBNqlI23tRnTWT0snUIw==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0",
        "scheduler": "^0.23.2"
      },
      "peerDependencies": {
        "react": "^18.3.1"
      }
    },
    "node_modules/react-refresh": {
      "version": "0.17.0",
      "resolved": "https://registry.npmjs.org/react-refresh/-/react-refresh-0.17.0.tgz",
      "integrity": "sha512-z6F7K9bV85EfseRCp2bzrpyQ0Gkw1uLoCel9XBVWPg/TjRj94SkJzUTGfOa4bs7iJvBWtQG0Wq7wnI0syw3EBQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/reactflow": {
      "version": "11.11.4",
      "resolved": "https://registry.npmjs.org/reactflow/-/reactflow-11.11.4.tgz",
      "integrity": "sha512-70FOtJkUWH3BAOsN+LU9lCrKoKbtOPnz2uq0CV2PLdNSwxTXOhCbsZr50GmZ+Rtw3jx8Uv7/vBFtCGixLfd4Og==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/background": "11.3.14",
        "@reactflow/controls": "11.2.14",
        "@reactflow/core": "11.11.4",
        "@reactflow/minimap": "11.7.14",
        "@reactflow/node-resizer": "2.2.14",
        "@reactflow/node-toolbar": "1.3.14"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/read-cache": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/read-cache/-/read-cache-1.0.0.tgz",
      "integrity": "sha512-Owdv/Ft7IjOgm/i0xvNDZ1LrRANRfew4b2prF3OWMQLxLfu3bS8FVhCsrSCMK4lR56Y9ya+AThoTpDCTxCmpRA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "pify": "^2.3.0"
      }
    },
    "node_modules/readdirp": {
      "version": "3.6.0",
      "resolved": "https://registry.npmjs.org/readdirp/-/readdirp-3.6.0.tgz",
      "integrity": "sha512-hOS089on8RduqdbhvQ5Z37A0ESjsqz6qnRcffsMU3495FuTdqSm+7bhJ29JvIOsBDEEnan5DPu9t3To9VRlMzA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "picomatch": "^2.2.1"
      },
      "engines": {
        "node": ">=8.10.0"
      }
    },
    "node_modules/resolve": {
      "version": "1.22.12",
      "resolved": "https://registry.npmjs.org/resolve/-/resolve-1.22.12.tgz",
      "integrity": "sha512-TyeJ1zif53BPfHootBGwPRYT1RUt6oGWsaQr8UyZW/eAm9bKoijtvruSDEmZHm92CwS9nj7/fWttqPCgzep8CA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0",
        "is-core-module": "^2.16.1",
        "path-parse": "^1.0.7",
        "supports-preserve-symlinks-flag": "^1.0.0"
      },
      "bin": {
        "resolve": "bin/resolve"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/reusify": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/reusify/-/reusify-1.1.0.tgz",
      "integrity": "sha512-g6QUff04oZpHs0eG5p83rFLhHeV00ug/Yf9nZM6fLeUrPguBTkTQOdpAWWspMh55TZfVQDPaN3NQJfbVRAxdIw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "iojs": ">=1.0.0",
        "node": ">=0.10.0"
      }
    },
    "node_modules/rollup": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/rollup/-/rollup-4.60.4.tgz",
      "integrity": "sha512-WHeFSbZYsPu3+bLoNRUuAO+wavNlocOPf3wSHTP7hcFKVnJeWsYlCDbr3mTS14FCizf9ccIxXA8sGL8zKeQN3g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/estree": "1.0.8"
      },
      "bin": {
        "rollup": "dist/bin/rollup"
      },
      "engines": {
        "node": ">=18.0.0",
        "npm": ">=8.0.0"
      },
      "optionalDependencies": {
        "@rollup/rollup-android-arm-eabi": "4.60.4",
        "@rollup/rollup-android-arm64": "4.60.4",
        "@rollup/rollup-darwin-arm64": "4.60.4",
        "@rollup/rollup-darwin-x64": "4.60.4",
        "@rollup/rollup-freebsd-arm64": "4.60.4",
        "@rollup/rollup-freebsd-x64": "4.60.4",
        "@rollup/rollup-linux-arm-gnueabihf": "4.60.4",
        "@rollup/rollup-linux-arm-musleabihf": "4.60.4",
        "@rollup/rollup-linux-arm64-gnu": "4.60.4",
        "@rollup/rollup-linux-arm64-musl": "4.60.4",
        "@rollup/rollup-linux-loong64-gnu": "4.60.4",
        "@rollup/rollup-linux-loong64-musl": "4.60.4",
        "@rollup/rollup-linux-ppc64-gnu": "4.60.4",
        "@rollup/rollup-linux-ppc64-musl": "4.60.4",
        "@rollup/rollup-linux-riscv64-gnu": "4.60.4",
        "@rollup/rollup-linux-riscv64-musl": "4.60.4",
        "@rollup/rollup-linux-s390x-gnu": "4.60.4",
        "@rollup/rollup-linux-x64-gnu": "4.60.4",
        "@rollup/rollup-linux-x64-musl": "4.60.4",
        "@rollup/rollup-openbsd-x64": "4.60.4",
        "@rollup/rollup-openharmony-arm64": "4.60.4",
        "@rollup/rollup-win32-arm64-msvc": "4.60.4",
        "@rollup/rollup-win32-ia32-msvc": "4.60.4",
        "@rollup/rollup-win32-x64-gnu": "4.60.4",
        "@rollup/rollup-win32-x64-msvc": "4.60.4",
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/run-parallel": {
      "version": "1.2.0",
      "resolved": "https://registry.npmjs.org/run-parallel/-/run-parallel-1.2.0.tgz",
      "integrity": "sha512-5l4VyZR86LZ/lDxZTR6jqL8AFE2S0IFLMP26AbjsLVADxHdhB/c0GUsH+y39UfCi3dzz8OlQuPmnaJOMoDHQBA==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "queue-microtask": "^1.2.2"
      }
    },
    "node_modules/scheduler": {
      "version": "0.23.2",
      "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.23.2.tgz",
      "integrity": "sha512-UOShsPwz7NrMUqhR6t0hWjFduvOzbtv7toDH1/hIrfRNIDBnnBWd0CwJTGvTpngVlmwGCdP9/Zl/tVrDqcuYzQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      }
    },
    "node_modules/semver": {
      "version": "6.3.1",
      "resolved": "https://registry.npmjs.org/semver/-/semver-6.3.1.tgz",
      "integrity": "sha512-BR7VvDCVHO+q2xBEWskxS6DJE1qRnb7DxzUrogb71CWoSficBxYsiAGd+Kl0mmq/MprG9yArRkyrQxTO6XjMzA==",
      "dev": true,
      "license": "ISC",
      "bin": {
        "semver": "bin/semver.js"
      }
    },
    "node_modules/source-map-js": {
      "version": "1.2.1",
      "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.1.tgz",
      "integrity": "sha512-UXWMKhLOwVKb728IUtQPXxfYU+usdybtUrK/8uGE8CQMvrhOpwvzDBwj0QhSL7MQc7vIsISBG8VQ8+IDQxpfQA==",
      "dev": true,
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/state-local": {
      "version": "1.0.7",
      "resolved": "https://registry.npmjs.org/state-local/-/state-local-1.0.7.tgz",
      "integrity": "sha512-HTEHMNieakEnoe33shBYcZ7NX83ACUjCu8c40iOGEZsngj9zRnkqS9j1pqQPXwobB0ZcVTk27REb7COQ0UR59w==",
      "license": "MIT"
    },
    "node_modules/sucrase": {
      "version": "3.35.1",
      "resolved": "https://registry.npmjs.org/sucrase/-/sucrase-3.35.1.tgz",
      "integrity": "sha512-DhuTmvZWux4H1UOnWMB3sk0sbaCVOoQZjv8u1rDoTV0HTdGem9hkAZtl4JZy8P2z4Bg0nT+YMeOFyVr4zcG5Tw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/gen-mapping": "^0.3.2",
        "commander": "^4.0.0",
        "lines-and-columns": "^1.1.6",
        "mz": "^2.7.0",
        "pirates": "^4.0.1",
        "tinyglobby": "^0.2.11",
        "ts-interface-checker": "^0.1.9"
      },
      "bin": {
        "sucrase": "bin/sucrase",
        "sucrase-node": "bin/sucrase-node"
      },
      "engines": {
        "node": ">=16 || 14 >=14.17"
      }
    },
    "node_modules/supports-preserve-symlinks-flag": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/supports-preserve-symlinks-flag/-/supports-preserve-symlinks-flag-1.0.0.tgz",
      "integrity": "sha512-ot0WnXS9fgdkgIcePe6RHNk1WA8+muPa6cSjeR3V8K27q9BB1rTE3R1p7Hv0z1ZyAc8s6Vvv8DIyWf681MAt0w==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/tailwind-merge": {
      "version": "2.6.1",
      "resolved": "https://registry.npmjs.org/tailwind-merge/-/tailwind-merge-2.6.1.tgz",
      "integrity": "sha512-Oo6tHdpZsGpkKG88HJ8RR1rg/RdnEkQEfMoEk2x1XRI3F1AxeU+ijRXpiVUF4UbLfcxxRGw6TbUINKYdWVsQTQ==",
      "license": "MIT",
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/dcastil"
      }
    },
    "node_modules/tailwindcss": {
      "version": "3.4.19",
      "resolved": "https://registry.npmjs.org/tailwindcss/-/tailwindcss-3.4.19.tgz",
      "integrity": "sha512-3ofp+LL8E+pK/JuPLPggVAIaEuhvIz4qNcf3nA1Xn2o/7fb7s/TYpHhwGDv1ZU3PkBluUVaF8PyCHcm48cKLWQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@alloc/quick-lru": "^5.2.0",
        "arg": "^5.0.2",
        "chokidar": "^3.6.0",
        "didyoumean": "^1.2.2",
        "dlv": "^1.1.3",
        "fast-glob": "^3.3.2",
        "glob-parent": "^6.0.2",
        "is-glob": "^4.0.3",
        "jiti": "^1.21.7",
        "lilconfig": "^3.1.3",
        "micromatch": "^4.0.8",
        "normalize-path": "^3.0.0",
        "object-hash": "^3.0.0",
        "picocolors": "^1.1.1",
        "postcss": "^8.4.47",
        "postcss-import": "^15.1.0",
        "postcss-js": "^4.0.1",
        "postcss-load-config": "^4.0.2 || ^5.0 || ^6.0",
        "postcss-nested": "^6.2.0",
        "postcss-selector-parser": "^6.1.2",
        "resolve": "^1.22.8",
        "sucrase": "^3.35.0"
      },
      "bin": {
        "tailwind": "lib/cli.js",
        "tailwindcss": "lib/cli.js"
      },
      "engines": {
        "node": ">=14.0.0"
      }
    },
    "node_modules/thenify": {
      "version": "3.3.1",
      "resolved": "https://registry.npmjs.org/thenify/-/thenify-3.3.1.tgz",
      "integrity": "sha512-RVZSIV5IG10Hk3enotrhvz0T9em6cyHBLkH/YAZuKqd8hRkKhSfCGIcP2KUY0EPxndzANBmNllzWPwak+bheSw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "any-promise": "^1.0.0"
      }
    },
    "node_modules/thenify-all": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/thenify-all/-/thenify-all-1.6.0.tgz",
      "integrity": "sha512-RNxQH/qI8/t3thXJDwcstUO4zeqo64+Uy/+sNVRBx4Xn2OX+OZ9oP+iJnNFqplFra2ZUVeKCSa2oVWi3T4uVmA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "thenify": ">= 3.1.0 < 4"
      },
      "engines": {
        "node": ">=0.8"
      }
    },
    "node_modules/tinyglobby": {
      "version": "0.2.16",
      "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.16.tgz",
      "integrity": "sha512-pn99VhoACYR8nFHhxqix+uvsbXineAasWm5ojXoN8xEwK5Kd3/TrhNn1wByuD52UxWRLy8pu+kRMniEi6Eq9Zg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "fdir": "^6.5.0",
        "picomatch": "^4.0.4"
      },
      "engines": {
        "node": ">=12.0.0"
      },
      "funding": {
        "url": "https://github.com/sponsors/SuperchupuDev"
      }
    },
    "node_modules/tinyglobby/node_modules/fdir": {
      "version": "6.5.0",
      "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",
      "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12.0.0"
      },
      "peerDependencies": {
        "picomatch": "^3 || ^4"
      },
      "peerDependenciesMeta": {
        "picomatch": {
          "optional": true
        }
      }
    },
    "node_modules/tinyglobby/node_modules/picomatch": {
      "version": "4.0.4",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.4.tgz",
      "integrity": "sha512-QP88BAKvMam/3NxH6vj2o21R6MjxZUAd6nlwAS/pnGvN9IVLocLHxGYIzFhg6fUQ+5th6P4dv4eW9jX3DSIj7A==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/to-regex-range": {
      "version": "5.0.1",
      "resolved": "https://registry.npmjs.org/to-regex-range/-/to-regex-range-5.0.1.tgz",
      "integrity": "sha512-65P7iz6X5yEr1cwcgvQxbbIw7Uk3gOy5dIdtZ4rDveLqhrdJP+Li/Hx6tyK0NEb+2GCyneCMJiGqrADCSNk8sQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "is-number": "^7.0.0"
      },
      "engines": {
        "node": ">=8.0"
      }
    },
    "node_modules/ts-interface-checker": {
      "version": "0.1.13",
      "resolved": "https://registry.npmjs.org/ts-interface-checker/-/ts-interface-checker-0.1.13.tgz",
      "integrity": "sha512-Y/arvbn+rrz3JCKl9C4kVNfTfSm2/mEp5FSz5EsZSANGPSlQrpRI5M4PKF+mJnE52jOO90PnPSc3Ur3bTQw0gA==",
      "dev": true,
      "license": "Apache-2.0"
    },
    "node_modules/update-browserslist-db": {
      "version": "1.2.3",
      "resolved": "https://registry.npmjs.org/update-browserslist-db/-/update-browserslist-db-1.2.3.tgz",
      "integrity": "sha512-Js0m9cx+qOgDxo0eMiFGEueWztz+d4+M3rGlmKPT+T4IS/jP4ylw3Nwpu6cpTTP8R1MAC1kF4VbdLt3ARf209w==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/browserslist"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "escalade": "^3.2.0",
        "picocolors": "^1.1.1"
      },
      "bin": {
        "update-browserslist-db": "cli.js"
      },
      "peerDependencies": {
        "browserslist": ">= 4.21.0"
      }
    },
    "node_modules/use-sync-external-store": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/use-sync-external-store/-/use-sync-external-store-1.6.0.tgz",
      "integrity": "sha512-Pp6GSwGP/NrPIrxVFAIkOQeyw8lFenOHijQWkUTrDvrF4ALqylP2C/KCkeS9dpUM3KvYRQhna5vt7IL95+ZQ9w==",
      "license": "MIT",
      "peerDependencies": {
        "react": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0"
      }
    },
    "node_modules/util-deprecate": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz",
      "integrity": "sha512-EPD5q1uXyFxJpCrLnCc1nHnq3gOa6DZBocAIiI2TaSCA7VCJ1UJDMagCzIkXNsUYfD1daK//LTEQ8xiIbrHtcw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/vite": {
      "version": "5.4.21",
      "resolved": "https://registry.npmjs.org/vite/-/vite-5.4.21.tgz",
      "integrity": "sha512-o5a9xKjbtuhY6Bi5S3+HvbRERmouabWbyUcpXXUA1u+GNUKoROi9byOJ8M0nHbHYHkYICiMlqxkg1KkYmm25Sw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "esbuild": "^0.21.3",
        "postcss": "^8.4.43",
        "rollup": "^4.20.0"
      },
      "bin": {
        "vite": "bin/vite.js"
      },
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      },
      "funding": {
        "url": "https://github.com/vitejs/vite?sponsor=1"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.3"
      },
      "peerDependencies": {
        "@types/node": "^18.0.0 || >=20.0.0",
        "less": "*",
        "lightningcss": "^1.21.0",
        "sass": "*",
        "sass-embedded": "*",
        "stylus": "*",
        "sugarss": "*",
        "terser": "^5.4.0"
      },
      "peerDependenciesMeta": {
        "@types/node": {
          "optional": true
        },
        "less": {
          "optional": true
        },
        "lightningcss": {
          "optional": true
        },
        "sass": {
          "optional": true
        },
        "sass-embedded": {
          "optional": true
        },
        "stylus": {
          "optional": true
        },
        "sugarss": {
          "optional": true
        },
        "terser": {
          "optional": true
        }
      }
    },
    "node_modules/yallist": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/yallist/-/yallist-3.1.1.tgz",
      "integrity": "sha512-a4UGQaWPH59mOXUYnAG2ewncQS4i4F43Tv3JoAM+s2VDAmS9NsK8GpDMLrCHPksFT7h3K6TOoUNn2pb7RoXx4g==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/zustand": {
      "version": "4.5.7",
      "resolved": "https://registry.npmjs.org/zustand/-/zustand-4.5.7.tgz",
      "integrity": "sha512-CHOUy7mu3lbD6o6LJLfllpjkzhHXSBlX8B9+qPddUsIfeF5S/UZ5q0kmCsnRqT1UHFQZchNFDDzMbQsuesHWlw==",
      "license": "MIT",
      "dependencies": {
        "use-sync-external-store": "^1.2.2"
      },
      "engines": {
        "node": ">=12.7.0"
      },
      "peerDependencies": {
        "@types/react": ">=16.8",
        "immer": ">=9.0.6",
        "react": ">=16.8"
      },
      "peerDependenciesMeta": {
        "@types/react": {
          "optional": true
        },
        "immer": {
          "optional": true
        },
        "react": {
          "optional": true
        }
      }
    }
  }
}

```

**File: `package.json`**
```json
{
  "name": "nexus-ide",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  },
  "dependencies": {
    "@monaco-editor/react": "^4.6.0",
    "axios": "^1.16.1",
    "clsx": "^2.1.1",
    "js-yaml": "^4.1.0",
    "lucide-react": "^0.453.0",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "reactflow": "^11.11.4",
    "tailwind-merge": "^2.5.4",
    "zustand": "^4.5.5"
  },
  "devDependencies": {
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "autoprefixer": "^10.4.20",
    "postcss": "^8.4.47",
    "tailwindcss": "^3.4.14",
    "vite": "^5.4.10"
  }
}

```

**File: `postcss.config.js`**
```javascript
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}

```

**File: `tailwind.config.js`**
```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: '#0A0A0E',
      }
    },
  },
  plugins: [],
}

```

**File: `vite.config.js`**
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
})

```

**File: `FRONT.md`**
```markdown

# FRONTEND TECHNICAL ARCHITECTURE (React + Monaco + REST)

## 1. Overview

This document defines the highly detailed technical implementation strategy for the NEXUS IDE frontend. It transitions the visual prototype into a fully functional, production-ready React application. The architecture relies on strict component separation, bidirectional state synchronization between visual graphs and configuration files, and robust REST APIs.

## 2. Core Technology Stack & Libraries

* **Framework:** React 18 (Vite, TypeScript recommended for strict typing)
* **Styling:** Tailwind CSS + `clsx` & `tailwind-merge` (for dynamic glassmorphism class construction)
* **Code Editor:** `@monaco-editor/react` (v4.6+)
* **Graph Engine:** `reactflow` (v11+)
* **State Management:** `zustand` (v4+)
* **Data Parsing:** `js-yaml` (for serialization/deserialization)
* **Icons:** `lucide-react` (or inline SVGs matching the premium design)

## 3. Component Tree Architecture

The application should be heavily modularized.

```text
src/
├── components/
│   ├── layout/
│   │   ├── Sidebar.tsx        # File tree and workspace commands
│   │   ├── TopTabs.tsx        # Tab switching logic (Code vs Graph)
│   │   └── CopilotPanel.tsx   # Right-side AI chat interface
│   ├── editor/
│   │   └── MonacoWrapper.tsx  # Configured Monaco editor instance
│   ├── flow/
│   │   ├── FlowCanvas.tsx     # React Flow wrapper
│   │   ├── nodes/             # Custom glassmorphism node components
│   │   │   ├── MainNode.tsx
│   │   │   ├── SummaryNode.tsx
│   │   │   └── CriticNode.tsx
│   │   └── edges/             # Custom glowing edges
│   └── shared/
│       └── HexagonIcon.tsx    # Reusable UI assets

```

## 4. State Management (Zustand Store)

A single global store should manage the IDE state to prevent prop drilling.

```typescript
interface NexusStore {
  // UI State
  activeTab: 'code' | 'graph';
  setActiveTab: (tab: 'code' | 'graph') => void;
  
  // File System State
  activeFilePath: string | null;
  fileContent: string;
  setFileContent: (content: string) => void;
  
  // Graph State (React Flow)
  nodes: Node[];
  edges: Edge[];
  onNodesChange: (changes: NodeChange[]) => void;
  onEdgesChange: (changes: EdgeChange[]) => void;
  
  // Sync Logic
  syncYamlToGraph: (yamlString: string) => void;
  syncGraphToYaml: () => string; // Returns YAML string
}

```

## 5. Bidirectional Sync Logic (YAML <-> React Flow)

This is the most critical engineering challenge.

### A. YAML to Graph (Parsing)

Triggered when the user opens `agent_flow.yaml` or edits it in Monaco.

1. Use `js-yaml.load(yamlString)`.
2. Iterate over `parsedData.nodes`:
* Map `type` to React Flow `nodeTypes` (e.g., `MAIN` -> `MainNode`).
* Apply layout algorithm (e.g., `dagre`) or static predefined `x, y` positions if missing.
* Map `model`, `instruction` to `data` payload for the custom node component.


3. Iterate over `parsedData.edges`:
* Map `source` and `target` to React Flow edge format.
* Apply custom edge styling (e.g., animated glow).



### B. Graph to YAML (Serialization)

Triggered when the user drags a node, connects an edge, or clicks "Sync to YAML".

1. Extract relevant data from Zustand `nodes` array (ignoring UI-only props like `selected`, `dragging`).
2. Extract connections from `edges` array.
3. Construct a clean JS Object matching the `NODE_BLOCKS.md` schema.
4. Use `js-yaml.dump(cleanObject)` and send via `PUT /api/fs`.

## 6. Monaco Editor Deep Integration

* **Theme Initialization:** Hook into Monaco's `beforeMount` to define a custom theme (`NexusDark`) that matches `#0A0A0E` background and uses custom token colors for Python/YAML.
* **Auto-Resize:** Ensure `<Editor />` is wrapped in a container with `flex-1 overflow-hidden` and uses the `AutomaticLayout` prop.
* **Debounced Save:** Wrap the `onChange` event in a 1000ms debounce function to prevent spamming the REST API while the user types.

## 7. REST API Architecture (Strict Payloads)

### A. File System

* **`GET /api/fs/tree`**
* *Response:* `[{ "name": "core_logic", "type": "dir", "children": [...] }, ...]`


* **`GET /api/fs/file?path={string}`**
* *Response:* `{ "content": "import pandas...", "last_modified": 1715420000 }`


* **`PUT /api/fs/file`**
* *Payload:* `{ "path": "workflows/agent_flow.yaml", "content": "name: pipeline..." }`
* *Response:* `200 OK`



### B. Copilot & AI Execution

* **`POST /api/copilot/chat`**
* *Payload:* `{ "message": "Optimize this", "context": { "file": "main.py", "content": "..." } }`
* *Response:* `{ "role": "model", "text": "Here is the optimized code..." }`


* **`POST /api/workflow/execute`**
* *Payload:* `{ "entry_node": "node_main_1" }`
* *Response:* `{ "job_id": "job-12345" }`



### C. Execution Telemetry (Polling)

* **`GET /api/workflow/status?job_id=job-12345`** (Polled every 2s)
* *Response:*
```json
{
  "status": "running",
  "active_nodes": ["node_summary_1"],
  "logs": ["[10:00:01] MAIN finished", "[10:00:02] SUMMARY started"],
  "telemetry": { "tokens_used": 1540 }
}

```





## 8. Development Phasing for CLI Agent

**Instruct the AI CLI to build the app in the exact following order:**

1. **Phase 1: Foundation (Vite + Tailwind + Zustand)**
* Scaffold the app, set up Tailwind colors (`#0A0A0E`, `#10b981`, etc.).
* Create the base Layout (`Sidebar`, `CopilotPanel`, central area).
* Implement the Zustand store skeleton.


2. **Phase 2: Editor Integration**
* Integrate `@monaco-editor/react`.
* Implement custom theme and tab-switching logic.
* Mock the `GET /api/fs/file` to display dummy code.


3. **Phase 3: React Flow & Custom Nodes**
* Build the custom node components (`node-block` CSS class from prototype).
* Render static data in the Flow view.


4. **Phase 4: The YAML Bridge (The core feature)**
* Integrate `js-yaml`.
* Write the exact mapping functions: `parseYamlToGraph` and `serializeGraphToYaml`.
* Bind these functions to Monaco's `onChange` and React Flow's `onNodesChange`.


5. **Phase 5: Copilot & REST API**
* Build the Chat UI interactions.
* Hook up `fetch` requests for actual backend logic (or mock if backend is not ready).
* Implement the polling loop for execution status.



```

Сподіваюсь, цей варіант ідеально підійде для прямого копіювання у ваш проєкт. Успіхів з хакатоном!

```
```

**File: `GEMINI.md`**
```markdown
# SYSTEM INSTRUCTION FOR CLI AGENT: NEXUS IDE FRONTEND BUILD

## 1. Role & Objective
You are an Expert Frontend Engineer and React Architect. Your objective is to build the "NEXUS IDE", a Web IDE for visual AI agent orchestration.
You must transition a static HTML/Tailwind prototype into a production-ready React 18 application (using Vite) while strictly adhering to the provided architecture and node schemas.

## 2. Context Files to Ingest
Before writing any code, you MUST read and analyze the following files in the repository:
1. `design.html` - Contains the exact DOM structure, Tailwind classes, glassmorphism CSS, and layout logic. Your React components MUST look exactly like this.
2. `FROM.md` (Frontend Architecture Spec) - Defines the component tree, Zustand state management, bidirectional YAML<->Graph sync logic, and REST API payloads.
3. `NODE_BLOKS.md` - Defines the strict schema for the nodes that need to be parsed from YAML into the React Flow graph.

## 3. Technology Stack Requirements
* **Build Tool:** Vite (React + TypeScript/JavaScript)
* **Styling:** Tailwind CSS (extract custom styles from `design.html` into `index.css`)
* **Dependencies to Install:** * `@monaco-editor/react` (Code Editor)
  * `reactflow` (Node Graph)
  * `zustand` (State Management)
  * `js-yaml` (Data Parsing)
  * `lucide-react` (Icons)
  * `clsx`, `tailwind-merge` (Class manipulation)

## 4. Execution Plan (Follow Strictly)

### Phase 1: Initialization & Layout
1. Initialize a Vite React project in the current directory (do not overwrite `.venv`).
2. Install the required dependencies.
3. Extract the custom CSS from `<style>` in `design.html` and place it in the global stylesheet.
4. Break down `design.html` into layout components: `Sidebar`, `TopTabs`, `CopilotPanel`. Assemble them in `App.jsx`.

### Phase 2: State Management (Zustand)
1. Create `store.js` using Zustand.
2. Implement the state exactly as defined in `FROM.md` (activeTab, activeFilePath, fileContent, nodes, edges).

### Phase 3: Monaco Editor Integration
1. Create `MonacoWrapper.jsx` to replace the static `<pre>` code block from `design.html`.
2. Bind the editor's value to the Zustand store (`fileContent`).

### Phase 4: React Flow & Custom Nodes
1. Create custom React Flow node components (`MainNode.jsx`, `SummaryNode.jsx`, `CriticNode.jsx`).
2. Apply the exact CSS classes and structure from the `.node-block` elements in `design.html` to these React components.
3. Set up the `FlowCanvas.jsx` to render the nodes and edges from the Zustand store.

### Phase 5: The YAML Bridge
1. Implement the `js-yaml` parsing logic to convert the `agent_flow.yaml` schema (from `NODE_BLOKS.md`) into React Flow nodes/edges.
2. Ensure bidirectional synchronization.

## 5. Strict Constraints
* **NO DESIGN DEVIATION:** The final React app must look 100% identical to `design.html`. Keep the `#0A0A0E` background, glassmorphism panels (`bg-white/[0.02]`), and glowing node borders.
* **MODULARITY:** Do not dump everything into `App.jsx`. Follow the component tree defined in `FROM.md`.
* **MOCK API FIRST:** For now, mock the REST API calls (`fetch` wrappers) returning dummy data to ensure the UI is functional.

Execute Phase 1 to Phase 5 sequentially. Confirm completion of each phase.
```

**File: `NODE_BLOCKS.md`**
```markdown
# SYSTEM ARCHITECTURE & ORCHESTRATION

## 1. Integration Pipeline (Frontend to Backend)
This Visual Agent IDE acts as a frontend interface for complex LLM orchestration. The core synchronization pipeline operates as follows:
* **State Generation:** The React frontend maintains the node and edge state. Upon execution or export, this visual state is stripped of UI coordinates and compiled into a strict `.yaml` or `.json` configuration file.
* **Backend Orchestration:** The backend (Python/k3s) reads the YAML and constructs a Directed Acyclic Graph (DAG). It utilizes frameworks like LangGraph (or a high-performance core with state table synchronization) to manage the routing, memory, and execution flow between the LLM agents.
* **Real-time Sync:** The backend streams execution statuses, token telemetry, and exception logs back to the frontend via WebSockets. This triggers UI updates like "Thinking..." animations, error highlights, or terminal logs.

## 2. Universal Node Schema (Standard Pattern)
Every node within the YAML configuration must adhere to the following universal data structure. This ensures the backend knows exactly how to configure the model, mount files, and track performance.

```yaml
- id: "unique_node_identifier"   # e.g., "node_main_1"
  type: "NODE_CATEGORY"          # e.g., "MAIN", "SUMMARY", "ACTION_EXECUTOR"
  
  # 1. Model & Execution Configuration
  model_config:
    model: "gemini-2.5-flash"    # Target LLM or execution engine
    temperature: 0.2             # 0.0 (strict/analytical) to 1.0 (creative)
    mode: "sync"                 # "sync" (blocking pipeline) or "async" (parallel)
    
  # 2. I/O & Prompts
  instruction: |
    Multiline system prompt defining the node's exact role and expected output format.
  context_files:                 # Array of attached knowledge bases or scripts
    - "Project/FILE.py"
    - "SKILLS/ML_skill.md"
  
  # 3. Telemetry & Limitations (Monitored by backend)
  performance:
    max_tokens_out: 4096         # Hard limit for output generation
    tokens_used_in: 0            # (Dynamic) Updated via WebSocket during execution
    tokens_used_out: 0           # (Dynamic) Updated via WebSocket during execution
    execution_time_ms: 0         # (Dynamic) Latency tracking for graph optimization
```
## Overview
This document defines the standard node architecture for the Visual Agent IDE. These nodes represent the building blocks of an AI agent workflow. Each node serves a specific role in the pipeline, parsing structured data (JSON/YAML) and interacting with the frontend UI.

## Node Types & Specifications

### 1. MAIN (Orchestrator / Brain)
* **Description:** The primary LLM router. Receives the initial prompt, manages token distribution, and delegates tasks to other nodes. It acts as the central decision-maker.
* **Visual Style:** Green (`#4ADE80`). Large hex or rounded rectangle. Features a "Thinking..." animated state.
* **Inputs:** `System Prompt`, `User Query`, `Context[]`
* **Outputs:** `Task_Delegation_JSON`, `Direct_Response`
* **Metadata:** `Model_Selection` (e.g., Gemini 1.5, GPT-4o), `Token_Limit`, `Temperature`.

### 2. SUMMARY (Reflector / Analyst)
* **Description:** Analyzes the output and internal reasoning (Chain of Thought) of the MAIN node. It extracts key insights, compresses long outputs to save tokens, and passes this condensed state to peripheral agents.
* **Visual Style:** Yellow (`#FACC15`). Compact node.
* **Inputs:** `Raw_LLM_Output`, `Execution_Logs`
* **Outputs:** `Condensed_Summary_Markdown`, `Key_Insights_Array`
* **Metadata:** `Attention_Focus` (e.g., >attentive, >creative).

### 3. ACTION_EXECUTOR (The Hands / Runner)
* **Description:** The execution environment. This node physically runs the scripts generated by the MAIN node. It handles isolated Python execution, SQL queries, or C++ core interactions for system automation tasks.
* **Visual Style:** Purple or Blue (`#60A5FA` / `#C084FC`). Includes a progress indicator/spinner.
* **Inputs:** `Executable_Code_String`, `Environment_Variables`
* **Outputs:** `STDOUT`, `STDERR`, `Execution_Status_Code`
* **Metadata:** `Runtime_Env` (Python 3.12, SQL Engine, Bash).

### 4. CONTEXT_MEMORY (The Storage / RAG)
* **Description:** Manages state table synchronization and long-term memory. Connects the workflow to external vector databases, local `.md` skill files (e.g., `ML_skill.md`), or past conversation history.
* **Visual Style:** Cyan (`#22D3EE`). Stacked database icon.
* **Inputs:** `Search_Query`, `Relevance_Threshold`
* **Outputs:** `Retrieved_Documents_Array`, `Context_String`
* **Metadata:** `Storage_Type` (Local Files, Vector DB, Redis).

### 5. CRITIC_GUARDRAIL (The Validator / Exception Checker)
* **Description:** The logic and security gatekeeper. Placed after MAIN or ACTION nodes to catch exceptions, prevent memory leaks, validate syntax, and detect hallucinations. If it fails, it reroutes the flow back with an error payload.
* **Visual Style:** Red (`#F87171`). Hexagon with a warning symbol.
* **Inputs:** `Pending_Output`, `Validation_Rules`
* **Outputs:** `Boolean_Pass`, `Error_Feedback_Loop`
* **Metadata:** `Strictness_Level` (Low, Medium, High).

### 6. HUMAN_IN_THE_LOOP (The Breakpoint)
* **Description:** Halts the automated execution graph to request manual approval or input from the user via the frontend Chat/Agent Panel.
* **Visual Style:** Orange (`#FB923C`). Features a pause/breakpoint icon.
* **Inputs:** `Approval_Request_Message`, `Preview_Data`
* **Outputs:** `User_Decision` (Approve/Reject/Modify), `Injected_User_Prompt`
* **Metadata:** `Timeout_Duration`.

### 7. DATA_PARSER (The Formatter)
* **Description:** Cleans and structures raw LLM text into strict machine-readable formats. Uses regex or strictly typed LLM calls to ensure the output matches a specific schema before sending it to APIs or databases.
* **Visual Style:** Gray (`#9CA3AF`). Code bracket brackets `{ }` icon.
* **Inputs:** `Unstructured_Text`, `Target_Schema`
* **Outputs:** `Validated_JSON`, `Validated_YAML`
* **Metadata:** `Schema_Definition`.
```

**File: `SYSTEM.md`**
```markdown
# AI CI/CD Pipeline — System Architecture

## Overview

This is a self-hosted AI-powered CI/CD pipeline running on a hybrid Kubernetes cluster. It automatically reviews pull requests using multiple LLM models, blocks merges on critical vulnerabilities, builds Docker images, and deploys applications — all triggered by git events.

---

## Infrastructure

### Nodes

| Node | Role | Arch | Location |
|------|------|------|----------|
| `cicd-master` | K3s Master + Control Plane | amd64 | DigitalOcean Droplet (165.232.70.148) |
| `armbian` | K3s Worker (Edge) | arm64 | X96 Mini TV Box (home network) |

Nodes are connected via **Tailscale VPN**:
- Master Tailscale IP: `100.87.178.35`
- Worker Tailscale IP: `100.83.209.28`

K3s uses `--flannel-iface=tailscale0` so all pod traffic routes through the encrypted VPN tunnel.

---

## Services

### Forgejo (VCS)
- **URL**: `http://forgejo.100.87.178.35.nip.io`
- **Namespace**: `forgejo`
- **Internal**: `http://forgejo-http.forgejo.svc.cluster.local:3000`
- Self-hosted Git server (GitHub alternative)
- Protected branches: `main` and `dev` require 1 approval, no direct push
- Sends webhook events to `webhook-svc` on every PR and push

### Kafka (Message Bus)
- **Namespace**: `kafka`
- **Internal**: `kafka.kafka.svc.cluster.local:9092`
- **Mode**: KRaft (no ZooKeeper), PLAINTEXT, single node
- **Topics**:
  - `ai-review` — triggered on PR open/update
  - `docker-build` — triggered on push to `main` or `dev`

### Webhook Service (`webhook-svc`)
- **Type**: FastAPI + uvicorn
- **Internal**: `http://webhook-svc.default.svc.cluster.local:8000`
- **Node**: amd64 (master)
- Receives Forgejo webhook HTTP POST requests
- Parses event type and branch, produces structured messages to Kafka
- Logic:
  - PR to `dev` → `ai-review` topic with `pr_type: feature_to_dev`, `emoji: 🟦`
  - PR to `main` → `ai-review` topic with `pr_type: dev_to_main`, `emoji: 🟨`
  - Push to `dev` or `main` → `docker-build` topic

### AI Agent (`ai-agent`)
- **Type**: Python asyncio service (runs as systemd on master host, not in K8s)
- **Systemd unit**: `/etc/systemd/system/ai-agent.service`
- **Venv**: `/root/cicd-project/venv`
- **Kafka group**: `ai-agent-final-group`
- Consumes `ai-review` topic
- For each PR:
  1. Fetches `.diff` from Forgejo API
  2. Clones full repo into `/tmp/repo-{pr_number}/`, checks out PR branch
  3. Sends diff to **4 Groq models** in parallel (async)
  4. Sends diff + full codebase to **Gemini CLI** via subprocess (sync, in executor)
  5. Aggregates results, checks for critical keywords
  6. Posts formatted Markdown comment to PR via Forgejo API
  7. Posts `REQUEST_CHANGES` or `APPROVED` review via Forgejo API

#### Groq Models (Micro-Review — diff only)
```
meta-llama/llama-4-scout-17b-16e-instruct
llama-3.3-70b-versatile
openai/gpt-oss-120b
qwen/qwen3-32b
```

#### Gemini CLI (Macro-Review — full codebase + diff)
- Runs as: `cat prompt.txt | gemini -p "..." --skip-trust`
- Authenticated via Google account session on host
- Sees entire repository for architectural analysis

#### Critical Vulnerability Detection
Keywords that trigger blocking:
```python
["sql injection", "remote code execution", "rce", "eval(",
 "критична вразливість", "критична помилка", "небезпечна"]
```
If detected → PR gets `REQUEST_CHANGES` review → merge blocked by branch protection.

### Deployer (`ai-deployer`)
- **Type**: Python service in K8s Deployment
- **Namespace**: `default`
- **Node**: amd64 (master)
- **Kafka group**: `deployer-group`
- Consumes `docker-build` topic
- For each push to `main`/`dev`:
  1. Clones repo
  2. Checks for `Dockerfile` (skips if missing)
  3. Runs `docker build` via mounted `/var/run/docker.sock`
  4. Imports image into K3s containerd via `k3s ctr images import`
  5. Runs `kubectl set image deployment/{app_name}` or creates new Deployment
- Uses kubeconfig mounted as ConfigMap with Tailscale IP (`100.87.178.35:6443`)

### Telegram Bot (`tg-bot`)
- **Type**: aiogram 3 + KafkaConsumer
- **Node**: arm64 (X96 worker) — runs on edge device at home
- **Kafka group**: `tg-bot-final-group`
- Consumes both `ai-review` and `docker-build` topics
- Sends notifications to Telegram group:
  - 🟦 New PR feature → dev
  - 🟨 New PR dev → main
  - 🟩 Merge to main (deploy triggered)
  - 🟨 Merge to dev

---

## Event Flow

```
Developer pushes feature branch
        │
        ▼
Forgejo detects push → developer opens PR (feature → dev)
        │
        ▼
Forgejo sends webhook POST to webhook-svc:8000/webhook
        │
        ▼
webhook-svc produces message to Kafka topic: ai-review
        │
        ├──────────────────────────────────┐
        ▼                                  ▼
ai-agent consumes                    tg-bot consumes
        │                                  │
        ▼                                  ▼
Fetches diff + clones repo         Sends 🟦 to Telegram
        │
        ├─────────────────────┐
        ▼                     ▼
Groq API (4 models)    Gemini CLI (full context)
        │                     │
        └──────────┬──────────┘
                   ▼
        Aggregated review comment
        posted to PR in Forgejo
                   │
                   ▼
        Critical? → REQUEST_CHANGES (merge blocked)
        Clean?   → APPROVED

─────────── After PR is approved and merged ───────────

Forgejo push event → webhook-svc → docker-build topic
        │
        ├──────────────────────────────────┐
        ▼                                  ▼
ai-deployer consumes               tg-bot sends 🟩
        │
        ▼
git clone → docker build → k3s import → kubectl set image
```

---

## Branch Strategy

```
main     ← production (auto-deploy on merge)
  ↑         requires 1 approval, no direct push
dev      ← integration branch
  ↑         requires 1 approval, no direct push
feature/* ← developer working branches (free push)
```

---

## API Endpoints Used

### Forgejo REST API (`/api/v1/`)
| Method | Path | Purpose |
|--------|------|---------|
| GET | `/repos/{owner}/{repo}/pulls/{index}.diff` | Fetch PR diff |
| GET | `/repos/{owner}/{repo}/pulls/{index}` | Get PR metadata + HEAD sha |
| POST | `/repos/{owner}/{repo}/issues/{index}/comments` | Post review comment |
| POST | `/repos/{owner}/{repo}/pulls/{index}/reviews` | Post approval/block |
| POST | `/repos/{owner}/{repo}/branches` | Create branch |
| POST | `/repos/{owner}/{repo}/branch_protections` | Set branch protection |
| PATCH | `/repos/{owner}/{repo}/branch_protections/{name}` | Update protection |

---

## Environment Variables

### ai-agent (systemd)
```
KAFKA_BROKER=10.43.33.220:9092
FORGEJO_URL=http://10.43.42.42:3000
FORGEJO_TOKEN=aecf2e83a87a84b43598a3efd7dda1469133813a
GROQ_API_KEY=gsk_...
```

### ai-deployer (K8s)
```
KAFKA_BROKER=kafka.kafka.svc.cluster.local:9092
KUBECONFIG=/root/.kube/config  (mounted ConfigMap)
```

### tg-bot (K8s, arm64 node)
```
KAFKA_BROKER=kafka.kafka.svc.cluster.local:9092
BOT_TOKEN=hardcoded in bot.py (known issue — move to secret)
CHAT_ID=hardcoded in bot.py (known issue — move to secret)
```

---

## Known Issues / Tech Debt

- `BOT_TOKEN` and `CHAT_ID` are hardcoded in `bot.py` — should be Kubernetes Secrets
- Gemini CLI daily quota limits on free tier — authenticated via Google account session
- `ai-agent` runs as systemd (not K8s) because Gemini CLI requires host session auth
- Kafka single-node (no replication) — not production-grade
- Bitnami Kafka image availability issues — using custom single-node manifest
- `/etc/hosts` manually patched on master for Kubernetes DNS resolution from host

---

## File Structure

```
/root/cicd-project/
├── webhook/
│   ├── webhook.py        # FastAPI webhook receiver
│   ├── Dockerfile
│   └── requirements.txt
├── agent/
│   ├── agent.py          # AI review agent (systemd)
│   └── agent-deploy.yaml # (legacy K8s manifest)
├── deployer/
│   ├── deployer.py       # Docker build + K8s deploy
│   ├── Dockerfile
│   ├── deployer-deploy.yaml
│   └── kubeconfig        # K3s config with Tailscale IP
└── venv/                 # Python venv for agent

/root/tgbot/              # on armbian (X96)
├── bot.py
└── Dockerfile
```

---

## Cluster State Commands

```bash
# All pods
kubectl get pods -A

# Logs
kubectl logs -f deployment/webhook-deploy
kubectl logs -f deployment/ai-deployer
kubectl logs -f deployment/tg-bot
journalctl -u ai-agent -f

# Kafka consumer groups lag
kubectl exec -it -n kafka deployment/kafka -- \
  /opt/bitnami/kafka/bin/kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 --list

# Services
kubectl get svc -A
```

```

**File: `docker-compose.yml`**
```yaml
services:
  qdrant:
    image: qdrant/qdrant:v1.9.0
    container_name: qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant_storage:/qdrant/storage

  kafka:
    image: apache/kafka:3.7.0
    container_name: kafka
    environment:
      - KAFKA_NODE_ID=1
      - KAFKA_PROCESS_ROLES=broker,controller
      - KAFKA_LISTENERS=PLAINTEXT://:9092,CONTROLLER://:9093
      - KAFKA_ADVERTISED_LISTENERS=PLAINTEXT://kafka:9092
      - KAFKA_CONTROLLER_QUORUM_VOTERS=1@kafka:9093
      - KAFKA_CONTROLLER_LISTENER_NAMES=CONTROLLER
      - KAFKA_LISTENER_SECURITY_PROTOCOL_MAP=PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT
      - KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR=1
      - KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS=0
      - KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR=1
      - KAFKA_TRANSACTION_STATE_LOG_MIN_ISR=1
    healthcheck:
      test: ["CMD", "/opt/kafka/bin/kafka-topics.sh", "--bootstrap-server", "localhost:9092", "--list"]
      interval: 10s
      timeout: 5s
      retries: 5

  agent-worker:
    build:
      context: .
      dockerfile: Dockerfile.worker
    container_name: agent-worker
    depends_on:
      kafka:
        condition: service_healthy
      qdrant:
        condition: service_started
    env_file:
      - .env
    environment:
      - KAFKA_BOOTSTRAP_SERVERS=kafka:9092
      - QDRANT_HOST=qdrant
      - QDRANT_PORT=6333
    volumes:
      - .:/app

volumes:
  qdrant_storage:

```

**File: `main.py`**
```python
import asyncio
import json
import os
import signal
import yaml
from dotenv import load_dotenv
from confluent_kafka import Consumer, Producer

# Імпорт компонентів Vector DB
from vector_db.memory import QdrantMemory
from vector_db.tool_registry import ToolRegistry

# Імпорт базових інструментів
from tools.web_search import WebSearchTool
from tools.file_system import FileSystemTool
from tools.python_executor import PythonExecutorTool
from tools.http_request import HttpTool

# Імпорт AI Engine компонентів
from engine.react_loop import AgentEngine
from engine.graph_compiler import GraphCompiler
from engine.copilot import CopilotEngine
from engine.dag_orchestrator import DagOrchestrator
from engine.tool_generator import ToolGenerator
from engine.consensus import ConsensusEngine

load_dotenv()

async def main():
    # 1. Налаштування Kafka
    kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    
    conf_consumer = {
        'bootstrap.servers': kafka_servers,
        'group.id': 'nexus-unified-worker-group',
        'auto.offset.reset': 'earliest'
    }
    
    producer = Producer({'bootstrap.servers': kafka_servers})
    consumer = Consumer(conf_consumer)
    
    # Підписка на всі ключові топіки (Quad Consumer Mode)
    topics = [
        'graph-generation-requests', 
        'node-execution-requests', 
        'workflow-execute-requests', 
        'copilot-requests'
    ]
    consumer.subscribe(topics)

    # 2. Ініціалізація інфраструктури та пам'яті
    qdrant_host = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port = int(os.getenv("QDRANT_PORT", 6333))
    
    memory = QdrantMemory(host=qdrant_host, port=qdrant_port)
    tool_registry = ToolRegistry(host=qdrant_host, port=qdrant_port)
    
    # 3. Реєстрація стартового набору інструментів
    tools_dict = {
        "web_search": WebSearchTool(),
        "file_system": FileSystemTool(),
        "python_executor": PythonExecutorTool(),
        "http_request": HttpTool()
    }
    for t_instance in tools_dict.values():
        tool_registry.register_tool(t_instance)

    # 4. Ініціалізація AI Engines
    api_key = os.getenv("GROQ_API_KEY")
    
    compiler = GraphCompiler(api_key=api_key, tool_registry=tool_registry)
    engine = AgentEngine(api_key=api_key, kafka_producer=producer, memory=memory, available_tools=tools_dict)
    copilot = CopilotEngine(api_key=api_key)
    dag_orchestrator = DagOrchestrator(agent_engine=engine, tool_registry=tool_registry)
    tool_generator = ToolGenerator(api_key=api_key, tool_registry=tool_registry)

    print(f"🚀 NEXUS Unified Worker запущено!")
    print(f"📡 Слухаю топіки: {', '.join(topics)}")

    run = True
    def stop(s, f): nonlocal run; run = False
    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)

    try:
        while run:
            # Використовуємо асинхронний poll, щоб не блокувати event loop
            msg = await asyncio.to_thread(consumer.poll, 1.0)
            
            if msg is None: continue
            if msg.error():
                print(f"⚠️ Kafka error: {msg.error()}")
                continue

            topic = msg.topic()
            try:
                payload = json.loads(msg.value().decode('utf-8'))
            except json.JSONDecodeError:
                print(f"❌ Помилка декодування JSON у топіку {topic}")
                continue
                
            task_id = payload.get("task_id", "unknown")

            # --- ГІЛКА 1: Генерація Графа (Зоопарк моделей) ---
            if topic == 'graph-generation-requests':
                prompt = payload.get("prompt")
                print(f"🏗️ Створення пайплайну для задачі: {task_id}")
                yaml_graph = await compiler.compile_graph(prompt)
                
                producer.produce(
                    'graph-generated', 
                    key=task_id, 
                    value=json.dumps({"task_id": task_id, "yaml": yaml_graph}).encode('utf-8')
                )
                producer.flush()

            # --- ГІЛКА 2: Ручне виконання ноди ---
            elif topic == 'node-execution-requests':
                prompt = payload.get("prompt")
                node_type = payload.get("node_type", "MAIN")
                requested_tools = payload.get("tools", [])
                
                # Витягуємо схеми інструментів для LLM
                schemas = [tool_registry.get_tool_schema(t) for t in requested_tools if tool_registry.get_tool_schema(t)]
                
                print(f"⚙️ Виконання ноди {node_type} [{task_id}]")
                await engine.run(task_id=task_id, prompt=prompt, node_type=node_type, tools=schemas)

            # --- ГІЛКА 3: Повне виконання DAG пайплайну ---
            elif topic == 'workflow-execute-requests':
                yaml_content = payload.get("yaml_content")
                if yaml_content:
                    print(f"⚡ Запуск оркестрації графа: {task_id}")
                    await dag_orchestrator.execute_workflow(task_id, yaml_content)
                else:
                    print(f"❌ Помилка: відсутній yaml_content для задачі {task_id}")

            # --- ГІЛКА 4: Copilot Чат в IDE ---
            elif topic == 'copilot-requests':
                print(f"💬 Copilot запит для сесії: {task_id}")
                response = await copilot.chat(
                    message=payload.get("message", ""),
                    active_file=payload.get("context_file", ""),
                    file_content=payload.get("context_content", ""),
                    history=payload.get("history", [])
                )
                
                producer.produce(
                    'copilot-responses', 
                    key=task_id, 
                    value=json.dumps({"task_id": task_id, "response": response}).encode('utf-8')
                )
                producer.flush()

    except Exception as e:
        print(f"❌ Критична помилка у воркері: {e}")
    finally:
        consumer.close()
        print("👋 Воркер зупинено.")

if __name__ == "__main__":
    asyncio.run(main())
sumer.close()
        print("👋 Воркер зупинено.")

if __name__ == "__main__":
    asyncio.run(main())

```

**File: `final_architecture.md`**
```markdown
# 🧠 Архітектурна Концепція: NEXUS AGENT (The Agent Factory)

## 1. Візія та Головна Концепція
Сьогодні ринок пропонує створювати ботів через ручний Drag-and-Drop. Наша концепція — **AI, що створює AI (Agent Factory)**. 

**NEXUS AGENT** — це не просто конструктор. Це потужний "Мета-Оркестратор", який спілкується з користувачем, розуміє бізнес-задачу і **самостійно плодить, програмує та налаштовує спеціалізованих міні-агентів** усередині ізольованих пісочниць. Граф на фронтенді — це не інструмент збірки, це *візуалізатор свідомості* та інтерфейс для ітеративного покращення.

---

## 2. Ключові Архітектурні Принципи (Execution Engine)

### 📐 Принцип 1: Triangulation (Консиліум Експертів)
Для уникнення галюцинацій та забезпечення accountability (відповідальності), критичні логічні рішення не приймаються однією моделлю. 
Ми паралельно запускаємо запит у **"Зоопарк моделей"** на базі Groq (напр., `llama-3.3-70b-versatile`, `qwen/qwen3-32b`, `gpt-oss-120b`). Моделі "штурмують" задачу, а окремий AI-суддя формує єдиний, найбільш об'єктивний план.

### 🗜 Принцип 2: Context Compression ("Не засирай контекст")
Агенти не тягнуть за собою всю історію виконання (напр., 100 викликів curl чи довгі логи). Робочий цикл кожної групи міні-агентів жорстко регламентований:
1. **Завдання** (що зробити).
2. **Консиліум / Дія** (виконання Tool Call).
3. **Верифікація** (окремий агент перевіряє результат на помилки).
4. **Summary** (Підсумок кроку).
У наступну ітерацію передається *тільки* короткий Summary та нове завдання. Це економить токени і утримує фокус LLM.

### 🛡 Принцип 3: Dynamic Sandboxing (Пісочниці)
Створений міні-агент виконується в окремому середовищі. Мета-Оркестратор не просто дає йому базові тулзи (веб-пошук), він **пише для нього кастомні інструменти** (Python-скрипти) під конкретну задачу і наділяє їх специфічними Guardrails (напр., `llama-prompt-guard-2-86m`).

---

## 3. UI/UX: Граф як "Дзеркало Свідомості"

Граф (Node Canvas) будується **після або під час** виконання, а не до нього.
Мета-Оркестратор класифікує сотні мікро-дій міні-агента у логічні блоки (Ноди / Шини даних).
* *Приклад:* Якщо агент 50 разів звернувся до API магазину, користувач бачить одну ноду "Збір даних продажів".
* Клікнувши на ноду, користувач бачить розгорнутий лог дій.
* **Міні-Оркестратор (Чат):** Якщо користувача щось не влаштовує, він пише в чат. Чат аналізує фідбек: якщо це дрібниця (змінити тон тексту) — він править системний промпт сам. Якщо проблема глобальна (змінити джерело даних) — він повертає задачу Мета-Оркестратору на повну ітерацію переробки.

---

## 4. Життєвий Цикл Створення Агента (Стратегія Demo & Release)

Щоб продемонструвати можливості платформи (Deploy Anywhere), процес розробки розбито на ітерації. Саме так система буде презентована на фінальному пітчі:

### 🟢 Stage 1: ALPHA (За 60 секунд)
* **Дія:** Користувач (через чат) вставляє сире ТЗ. Мета-Оркестратор задає 1-2 уточнюючих питання і миттєво генерує "Альфа-агента".
* **Суть:** Агент збирається з базових наявних скілів. 
* **Результат:** Користувач отримує віджет/API для Assisted-тестування. Він бачить, що агент працює, але логіка ще поверхнева.

### 🟡 Stage 2: BETA (Custom Engineering)
* **Дія:** Користувач дає фідбек: "Зроби аналіз глибшим, напиши парсер для конкретного сайту". 
* **Суть:** Мета-Оркестратор розуміє, що стандартних скілів не вистачає. Він **фізично генерує новий Python-код (Custom Tool)**, компілює його і впроваджує в ізольовану пам'ять Бета-агента.
* **Результат:** Агент отримує "адаптовані скіли", яких не було в системі 5 хвилин тому.

### 🚀 Stage 3: FINAL RELEASE (Deploy Anywhere)
* **Дія:** Після ітерацій верифікації (коли "Консиліум" і користувач задоволені), Мета-Оркестратор фіксує стан.
* **Суть:** Воркфлоу пакується у фінальний JSON/YAML маніфест. Надається стабільний REST API ключ або JS-віджет (iframe).
* **Результат:** Створений Агент працює на зовнішньому сайті (напр., в іншому вікні браузера), повністю незалежно від нашої IDE.

---

## 5. Технічна Реалізація (Under the Hood)
* **Шина Даних:** `Kafka` (KRaft mode) для маршрутизації подій між Оркестратором, Міні-агентами та UI.
* **Векторна База:** `Qdrant` для збереження контексту (Context Compression) та семантичного пошуку згенерованих інструментів.
* **Пайплайн Виконання:** Python (Async) з використанням нативного Tool Calling від Groq.
* **UI:** React Flow (для графа) + Monaco Editor + Zustand.
* **Деплой:** K3s (Kubernetes) для ізоляції згенерованих контейнерів-воркерів (або логічна ізоляція в єдиному pre-warmed контейнері для швидкості демо).11
```

**File: `tools/base_tool.py`**
```python
from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseTool(ABC):
    """
    Абстрактний базовий клас для всіх інструментів агента.
    """
    def __init__(self, name: str, description: str, parameters_schema: Dict[str, Any]):
        self.name = name
        self.description = description
        self.parameters_schema = parameters_schema

    @abstractmethod
    async def execute(self, **kwargs) -> Any:
        """
        Метод для виконання основної логіки інструменту.
        """
        pass

    def to_openai_tool(self) -> Dict[str, Any]:
        """
        Повертає опис інструменту у форматі OpenAI (для Groq).
        """
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters_schema
            }
        }

```

**File: `tools/web_search.py`**
```python
from tools.base_tool import BaseTool
from duckduckgo_search import DDGS
from typing import Any
import json

class WebSearchTool(BaseTool):
    """
    Інструмент для реального пошуку інформації в інтернеті через DuckDuckGo.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Пошуковий запит для пошукової системи"
                }
            },
            "required": ["query"]
        }
        super().__init__(
            name="web_search",
            description="Шукає актуальну інформацію в інтернеті. Повертає список сніпетів.",
            parameters_schema=schema
        )

    async def execute(self, query: str) -> str:
        try:
            results = []
            # Використовуємо DuckDuckGo для пошуку (безкоштовно, без API ключів)
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=3):
                    results.append({
                        "title": r.get("title"),
                        "body": r.get("body"),
                        "link": r.get("href")
                    })
            
            if not results:
                return f"На жаль, за запитом '{query}' нічого не знайдено."
                
            return json.dumps(results, ensure_ascii=False)
        except Exception as e:
            return f"Помилка під час пошуку: {str(e)}"

```

**File: `tools/file_system.py`**
```python
import os
from tools.base_tool import BaseTool
from typing import Any, Dict

class FileSystemTool(BaseTool):
    """
    Інструмент для безпечної роботи з файловою системою в межах директорії ./workspace.
    """
    def __init__(self):
        self.base_path = os.path.abspath("./workspace")
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)
            
        schema = {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string", 
                    "enum": ["read", "write", "list"],
                    "description": "Дія: прочитати, записати або переглянути список файлів"
                },
                "filename": {"type": "string", "description": "Ім'я файлу (для read/write)"},
                "content": {"type": "string", "description": "Вміст файлу (лише для write)"}
            },
            "required": ["action"]
        }
        super().__init__(
            name="file_system",
            description="Дозволяє читати, записувати та переглядати файли в папці ./workspace",
            parameters_schema=schema
        )

    def _get_safe_path(self, filename: str) -> str:
        safe_path = os.path.abspath(os.path.join(self.base_path, filename))
        if not safe_path.startswith(self.base_path):
            raise PermissionError("Спроба доступу за межі робочої директорії!")
        return safe_path

    async def execute(self, action: str, filename: str = None, content: str = None) -> str:
        try:
            if action == "list":
                files = os.listdir(self.base_path)
                return f"Файли в директорії: {', '.join(files) if files else 'пусто'}"
            
            if not filename:
                return "Помилка: Потрібно вказати ім'я файлу."
                
            path = self._get_safe_path(filename)
            
            if action == "read":
                if not os.path.exists(path):
                    return f"Помилка: Файл {filename} не існує."
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()
                    
            if action == "write":
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content or "")
                return f"Файл {filename} успішно записано."
                
            return "Невідома дія."
        except Exception as e:
            return f"Помилка файлової системи: {str(e)}"

```

**File: `tools/http_request.py`**
```python
import urllib.request
import urllib.parse
import json
from tools.base_tool import BaseTool
from typing import Any

class HttpTool(BaseTool):
    """
    Інструмент для виконання HTTP-запитів до зовнішніх API.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Повний URL для запиту"
                },
                "method": {
                    "type": "string",
                    "enum": ["GET", "POST"],
                    "description": "HTTP метод"
                },
                "headers": {
                    "type": "object",
                    "description": "Словник заголовків (опціонально)",
                    "additionalProperties": {"type": "string"}
                },
                "body": {
                    "type": "object",
                    "description": "JSON тіло запиту (опціонально, зазвичай для POST)",
                    "additionalProperties": True
                }
            },
            "required": ["url", "method"]
        }
        super().__init__(
            name="http_request",
            description="Виконує HTTP GET або POST запити. Дозволяє взаємодіяти зі сторонніми сервісами та API.",
            parameters_schema=schema
        )

    async def execute(self, url: str, method: str, headers: dict = None, body: dict = None) -> str:
        try:
            req_headers = headers or {}
            
            # Якщо є тіло, конвертуємо в байти і додаємо заголовок Content-Type
            data = None
            if body and method.upper() == "POST":
                data = json.dumps(body).encode('utf-8')
                if "Content-Type" not in req_headers:
                    req_headers["Content-Type"] = "application/json"

            req = urllib.request.Request(
                url=url, 
                data=data, 
                headers=req_headers, 
                method=method.upper()
            )

            with urllib.request.urlopen(req, timeout=10) as response:
                status = response.getcode()
                content = response.read().decode('utf-8')
                return f"Status: {status}\nResponse:\n{content}"

        except urllib.error.HTTPError as e:
            # Перехоплюємо помилки HTTP (404, 500 тощо), щоб агент міг їх прочитати
            error_content = e.read().decode('utf-8', errors='ignore')
            return f"HTTP Error {e.code}: {e.reason}\nDetails:\n{error_content}"
        except urllib.error.URLError as e:
            return f"Помилка з'єднання: {e.reason}"
        except Exception as e:
            return f"Непередбачена помилка під час HTTP-запиту: {str(e)}"

```

**File: `tools/python_executor.py`**
```python
import subprocess
import sys
from tools.base_tool import BaseTool
from typing import Any

class PythonExecutorTool(BaseTool):
    """
    Інструмент для виконання коду Python у фоновому процесі.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "Повний код Python для виконання"
                }
            },
            "required": ["code"]
        }
        super().__init__(
            name="python_executor",
            description="Виконує код Python та повертає STDOUT/STDERR. Має таймаут 10 секунд.",
            parameters_schema=schema
        )

    async def execute(self, code: str) -> str:
        try:
            # Виконання коду через subprocess для ізоляції
            process = subprocess.Popen(
                [sys.executable, "-c", code],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            try:
                stdout, stderr = process.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                return "Помилка: Перевищено таймаут виконання (10 секунд)."
                
            result = ""
            if stdout:
                result += f"STDOUT:\n{stdout}\n"
            if stderr:
                result += f"STDERR:\n{stderr}"
                
            return result or "Код виконано успішно (вихід порожній)."
            
        except Exception as e:
            return f"Критична помилка виконання: {str(e)}"

```

**File: `vector_db/memory.py`**
```python
from qdrant_client import QdrantClient
from qdrant_client.http import models
from fastembed import TextEmbedding
import uuid
from typing import List, Dict, Any

class QdrantMemory:
    """
    Клас для роботи з векторною базою даних Qdrant. 
    Тепер підтримує збереження та отримання контексту задачі.
    """
    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "agent_memory"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        try:
            if not self.client.collection_exists(self.collection_name):
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                )
        except Exception as e:
            print(f"Помилка Qdrant: {e}")

    def save_node_result(self, task_id: str, node_id: str, content: str):
        """Зберігає результат виконання конкретної ноди."""
        try:
            # Генеруємо ембедінг для семантичного пошуку в майбутньому
            embeddings = list(self.embedding_model.embed([content]))
            vector = [float(x) for x in embeddings[0]]
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={
                            "task_id": task_id,
                            "node_id": node_id,
                            "content": content,
                            "type": "node_result"
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"Помилка збереження результату ноди: {e}")

    def get_task_context(self, task_id: str) -> str:
        """Збирає всі попередні результати по задачі у єдиний контекст."""
        try:
            results, _ = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(key="task_id", match=models.MatchValue(value=task_id)),
                        models.FieldCondition(key="type", match=models.MatchValue(value="node_result"))
                    ]
                ),
                limit=100
            )
            
            if not results:
                return "Попередні кроки відсутні."
                
            context = "Контекст попередніх кроків виконання:\n"
            for res in results:
                node = res.payload.get("node_id")
                content = res.payload.get("content")
                context += f"--- Результат ноди {node} ---\n{content}\n"
            
            return context
        except Exception as e:
            print(f"Помилка отримання контексту: {e}")
            return "Не вдалося отримати контекст."

    def save_text(self, text: str, metadata: dict = None):
        """Збереження довільного тексту (стара реалізація для сумісності)."""
        try:
            embeddings = list(self.embedding_model.embed([text]))
            vector = [float(x) for x in embeddings[0]]
            self.client.upsert(
                collection_name=self.collection_name,
                points=[models.PointStruct(id=str(uuid.uuid4()), vector=vector, payload={"text": text, **(metadata or {})})]
            )
        except Exception as e:
            print(f"Помилка Qdrant: {e}")

```

**File: `vector_db/tool_registry.py`**
```python
from qdrant_client import QdrantClient
from qdrant_client.http import models
from fastembed import TextEmbedding
from tools.base_tool import BaseTool
import uuid
from typing import List, Dict, Any, Optional

class ToolRegistry:
    """
    Реєстр інструментів, що використовує Qdrant для семантичного пошуку підходящих інструментів для задачі.
    """
    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "tool_registry"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        try:
            if not self.client.collection_exists(self.collection_name):
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                )
        except Exception as e:
            print(f"❌ Помилка при створенні колекції реєстру: {e}")

    def register_tool(self, tool: BaseTool):
        """
        Реєструє інструмент у векторній базі даних.
        """
        try:
            description_text = f"Tool Name: {tool.name}. Description: {tool.description}"
            embeddings = list(self.embedding_model.embed([description_text]))
            vector = [float(x) for x in embeddings[0]]

            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={
                            "name": tool.name,
                            "description": tool.description,
                            "parameters": tool.parameters_schema,
                            "openai_format": tool.to_openai_tool()
                        }
                    )
                ]
            )
            print(f"🛠️ Інструмент '{tool.name}' зареєстровано.")
        except Exception as e:
            print(f"❌ Помилка при реєстрації інструменту: {e}")

    def find_tools_for_task(self, task_description: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Знаходить найбільш підходящі інструменти для конкретної задачі.
        """
        try:
            embeddings = list(self.embedding_model.embed([task_description]))
            vector = [float(x) for x in embeddings[0]]

            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=top_k
            )
            return [res.payload for res in results]
        except Exception as e:
            print(f"❌ Помилка при пошуку інструментів: {e}")
            return []

    def get_tool_schema(self, tool_name: str) -> Optional[Dict[str, Any]]:
        """
        Шукає схему інструменту за його точною назвою.
        Повертає формат, готовий для OpenAI/Groq API.
        """
        try:
            results, _ = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="name", 
                            match=models.MatchValue(value=tool_name)
                        )
                    ]
                ),
                limit=1
            )
            
            if results:
                # Повертаємо підготовлений openai_format (з type: function)
                return results[0].payload.get("openai_format")
            return None
        except Exception as e:
            print(f"❌ Помилка при отриманні схеми інструменту {tool_name}: {e}")
            return None

```

**File: `engine/dag_orchestrator.py`**
```python
import yaml
from engine.react_loop import AgentEngine
from vector_db.tool_registry import ToolRegistry

class DagOrchestrator:
    """
    Оркестратор для парсингу та виконання YAML пайплайнів (графів).
    Використовує топологічне сортування для визначення порядку виконання.
    """
    def __init__(self, agent_engine: AgentEngine, tool_registry: ToolRegistry):
        self.engine = agent_engine
        self.tool_registry = tool_registry

    def _topological_sort(self, nodes: list, edges: list) -> list:
        """
        Виконує топологічне сортування графа для визначення порядку виконання нод.
        Повертає список ID нод у правильному порядку.
        """
        in_degree = {node['id']: 0 for node in nodes}
        graph = {node['id']: [] for node in nodes}
        
        for edge in edges:
            src = edge.get('source')
            tgt = edge.get('target')
            if src in graph and tgt in in_degree:
                graph[src].append(tgt)
                in_degree[tgt] += 1
                
        # Знаходимо ноди без вхідних ребер (стартові)
        queue = [n_id for n_id, deg in in_degree.items() if deg == 0]
        sorted_nodes = []
        
        while queue:
            current = queue.pop(0)
            sorted_nodes.append(current)
            
            for neighbor in graph[current]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
                    
        if len(sorted_nodes) != len(nodes):
            raise ValueError("Граф містить цикли або некоректні зв'язки. Топологічне сортування неможливе.")
            
        return sorted_nodes

    async def execute_workflow(self, task_id: str, yaml_content: str):
        """
        Головний метод: парсить YAML і виконує ноди одна за одною.
        """
        try:
            print(f"🔄 Починаю розбір графа для задачі {task_id}...")
            # 1. Парсинг YAML
            workflow = yaml.safe_load(yaml_content)
            if not workflow or not isinstance(workflow, dict):
                raise ValueError("Некоректний YAML формат.")
                
            nodes = workflow.get('nodes', [])
            edges = workflow.get('edges', [])
            
            if not nodes:
                print(f"⚠️ Граф порожній.")
                return
                
            # Словник для швидкого доступу до даних ноди
            nodes_dict = {n['id']: n for n in nodes}
            
            # 2. Визначення порядку виконання
            execution_order = self._topological_sort(nodes, edges)
            print(f"📋 Порядок виконання графа: {' -> '.join(execution_order)}")
            
            # 3. Виконання кожної ноди по черзі
            for node_id in execution_order:
                node_data = nodes_dict[node_id]
                node_type = node_data.get('type', 'MAIN')
                instruction = node_data.get('instruction', '')
                tool_names = node_data.get('tools', [])
                
                print(f"▶️ Запуск ноди {node_id} (Тип: {node_type})")
                
                # Витягуємо схеми інструментів
                schemas_list = []
                for t_name in tool_names:
                    schema = self.tool_registry.get_tool_schema(t_name)
                    if schema:
                        schemas_list.append(schema)
                    else:
                        print(f"⚠️ Схему для інструмента '{t_name}' не знайдено.")

                # Виконуємо ReAct цикл для цієї ноди
                result = await self.engine.run(
                    task_id=task_id,
                    prompt=instruction,
                    node_type=node_type,
                    tools=schemas_list
                )
                
                # Перевірка на помилки (наприклад, CRITIC завалив валідацію або внутрішня помилка)
                if result and (result.startswith("Error") or "LIMIT REACHED" in result.upper()):
                    print(f"❌ Зупинка графа: Нода {node_id} завершилась з помилкою.")
                    # Відправляємо сигнал в Kafka про фейл пайплайну
                    self.engine._send_to_kafka(task_id, "workflow_failed", f"Пайплайн зупинено на ноді {node_id}. Причина: {result}", status="failed")
                    return
                    
            print(f"✅ Виконання графа для задачі {task_id} успішно завершено.")
            self.engine._send_to_kafka(task_id, "workflow_completed", "Всі ноди виконані успішно.", status="completed")
            
        except yaml.YAMLError as ye:
            print(f"❌ Помилка парсингу YAML: {ye}")
            self.engine._send_to_kafka(task_id, "error", f"YAML Parser Error: {ye}", status="failed")
        except Exception as e:
            print(f"❌ Критична помилка оркестрації графа: {e}")
            self.engine._send_to_kafka(task_id, "error", f"Orchestrator Error: {e}", status="failed")

```

**File: `engine/copilot.py`**
```python
import json
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    """
    Розумний AI-асистент для панелі IDE.
    Працює як маршрутизатор: може підказувати код, або автоматично 
    делегувати запит до ToolGenerator для створення нових інструментів.
    """
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.system_prompt = (
            "Ти NEXUS COPILOT - AI-асистент всередині IDE для створення мультиагентних графів. "
            "Допомагай користувачу писати Python код та конфігурувати YAML пайплайни. "
            "Завжди відповідай українською мовою. Будь лаконічним і технічно точним."
        )

    async def _check_intent(self, message: str) -> dict:
        """
        Прихований виклик LLM для класифікації наміру користувача.
        Визначає, чи хоче користувач створити новий інструмент.
        """
        intent_prompt = f"""
Чи просить користувач створити новий інструмент (скіл, функцію)? 
Відповідай строго у форматі JSON без жодних додаткових слів:
{{"is_tool_request": true/false, "tool_name": "вгадай_назву_на_англійській_з_нижнім_підкресленням", "task_description": "опис того що треба зробити"}}

Повідомлення користувача: {message}
"""
        try:
            response = await self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": intent_prompt}],
                temperature=0.0,
                response_format={"type": "json_object"} # Гарантує валідний JSON від Groq
            )
            
            content = response.choices[0].message.content.strip()
            return json.loads(content)
        except Exception as e:
            print(f"⚠️ Помилка аналізу наміру Copilot: {e}")
            return {"is_tool_request": False}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        """
        Обробляє повідомлення користувача.
        """
        # 1. Прихована перевірка наміру
        intent_data = await self._check_intent(message)
        
        # 2. Якщо користувач просить створити інструмент -> Делегуємо генератору
        if intent_data.get("is_tool_request"):
            tool_name = intent_data.get("tool_name", "custom_tool")
            task_description = intent_data.get("task_description", message)
            
            print(f"🛠️ Copilot розпізнав запит на створення інструмента: {tool_name}")
            
            # Викликаємо генератор
            result = await self.tool_generator.generate_and_register_tool(tool_name, task_description)
            return f"🛠️ **Створення інструмента:** `{tool_name}`\n\n{result}"
        
        # 3. Якщо це звичайне питання -> Працюємо як чат
        try:
            messages = [{"role": "system", "content": self.system_prompt}]
            
            if active_file:
                context = f"Поточний відкритий файл: {active_file}\nВміст файлу:\n```\n{file_content}\n```"
                messages.append({"role": "system", "content": context})
            
            for msg in history:
                role = "assistant" if msg.get("role") == "model" else msg.get("role", "user")
                text = msg.get("text") or msg.get("content", "")
                messages.append({"role": role, "content": text})
                
            messages.append({"role": "user", "content": message})
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"❌ Помилка Copilot: {str(e)}"

```

**File: `engine/graph_compiler.py`**
```python
import asyncio
import json
import yaml
from typing import List, Dict, Any
from groq import AsyncGroq
from vector_db.tool_registry import ToolRegistry

class GraphCompiler:
    """
    Генератор Графа виконання (Graph Compiler). 
    Реалізує концепцію 'Зоопарк моделей' для синтезу оптимального плану.
    """
    def __init__(self, api_key: str, tool_registry: ToolRegistry):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_registry = tool_registry
        # Моделі для зоопарку
        self.zoo_models = [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768"
        ]
        self.orchestrator_model = "llama-3.3-70b-versatile"

    async def _get_model_plan(self, model: str, user_prompt: str) -> str:
        """Отримує покроковий план від конкретної моделі."""
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "Ти архітектор ШІ-систем. Запропонуй покроковий план вирішення задачі."},
                    {"role": "user", "content": f"Задача: {user_prompt}"}
                ],
                max_tokens=1000
            )
            return f"--- План від {model} ---\n{response.choices[0].message.content}"
        except Exception as e:
            return f"Помилка моделі {model}: {str(e)}"

    async def compile_graph(self, user_prompt: str) -> str:
        """
        Головний метод: Зоопарк -> Синтез -> YAML
        """
        print(f"🏗️ Починаю компіляцію графа для: {user_prompt[:50]}...")

        # Крок 1: Паралельний запуск Зоопарку моделей
        tasks = [self._get_model_plan(model, user_prompt) for model in self.zoo_models]
        plans = await asyncio.gather(*tasks)
        combined_plans = "\n\n".join(plans)

        # Крок 2: Пошук інструментів у реєстрі
        relevant_tools = self.tool_registry.find_tools_for_task(user_prompt)
        tools_description = "\n".join([f"- {t['name']}: {t['description']}" for t in relevant_tools])

        # Крок 3: Синтез фінального YAML Головним Оркестратором
        synthesis_prompt = f"""
Проаналізуй 3 плани від різних моделей та доступні інструменти. 
Створи оптимальний граф виконання у форматі YAML.

Доступні інструменти:
{tools_description}

Плани моделей:
{combined_plans}

ВИМОГИ ДО YAML:
1. Використовуй строго вузли типів: MAIN, SUMMARY, ACTION_EXECUTOR, CRITIC.
2. Кожен вузол має містити: id, type, instruction, tools (список назв).
3. Структура:
   name: pipeline_name
   nodes:
     - id: node_1
       type: ACTION_EXECUTOR
       instruction: "що зробити"
       tools: ["назва_інструменту"]
   edges:
     - source: node_1
       target: node_2

Поверни ТІЛЬКИ чистий YAML.
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.orchestrator_model,
                messages=[
                    {"role": "system", "content": "Ти Головний Оркестратор. Твоя єдина задача - генерувати валідний YAML граф."},
                    {"role": "user", "content": synthesis_prompt}
                ],
                temperature=0.1
            )
            yaml_content = response.choices[0].message.content
            # Очищення від markdown-тегів, якщо вони є
            yaml_content = yaml_content.replace("```yaml", "").replace("```", "").strip()
            return yaml_content
        except Exception as e:
            return f"Error during synthesis: {str(e)}"

```

**File: `engine/react_loop.py`**
```python
import json
import time
from typing import List, Dict, Any, Optional
from groq import AsyncGroq
from tools.base_tool import BaseTool
from confluent_kafka import Producer
from vector_db.memory import QdrantMemory

class AgentEngine:
    """
    Оновлений Agent Engine з реальною підтримкою виконання інструментів.
    """
    def __init__(self, api_key: str, kafka_producer: Producer, memory: QdrantMemory, available_tools: Dict[str, BaseTool]):
        self.client = AsyncGroq(api_key=api_key)
        self.producer = kafka_producer
        self.memory = memory
        self.available_tools = available_tools
        self.topic_logs = "agent-steps"
        self.model = "llama-3.3-70b-versatile"
        
        self.node_prompts = {
            "MAIN": "Ти головний координатор. Керуй потоком та аналізуй загальний прогрес.",
            "ACTION_EXECUTOR": "Ти виконавець. Використовуй інструменти (Python, файли, HTTP) для реалізації задачі.",
            "CRITIC": "Ти валідатор. Твоя задача - перевірити результат попередньої ноди на основі наданого контексту. Поверни 'PASS' або зауваження.",
            "SUMMARY": "Ти аналітик. Синтезуй фінальний звіт на основі всіх попередніх результатів."
        }

    def _send_to_kafka(self, task_id: str, step_type: str, content: Any, status: str = "processing"):
        payload = {
            "task_id": task_id,
            "status": status,
            "step_type": step_type,
            "content": content,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        self.producer.produce(self.topic_logs, key=task_id, value=json.dumps(payload).encode('utf-8'))
        self.producer.flush()

    async def run(self, task_id: str, prompt: str, node_type: str = "MAIN", tools: List[Dict[str, Any]] = None, max_steps: int = 10):
        """
        Запускає ReAct-цикл. Виконує реальні виклики інструментів.
        """
        history_context = self.memory.get_task_context(task_id)
        
        base_role = self.node_prompts.get(node_type, "Ти AI-агент.")
        system_content = f"""
{base_role}
Завжди відповідай українською мовою.

{history_context}

Поточна підзадача: {prompt}
"""
        
        messages = [{"role": "system", "content": system_content}]
        messages.append({"role": "user", "content": prompt})
        
        step = 0
        final_answer = ""
        
        while step < max_steps:
            step += 1
            try:
                self._send_to_kafka(task_id, "thought", f"[{node_type}] Крок {step}. Аналізую...")

                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    tools=tools if tools else None,
                    tool_choice="auto" if tools else None,
                    temperature=0.1
                )
                
                msg = response.choices[0].message
                messages.append(msg)

                if msg.tool_calls:
                    for tc in msg.tool_calls:
                        tool_name = tc.function.name
                        function_args = json.loads(tc.function.arguments)
                        
                        self._send_to_kafka(task_id, "action", {"tool": tool_name, "args": function_args})
                        
                        # Реальне виконання інструменту
                        observation = ""
                        try:
                            if tool_name in self.available_tools:
                                tool_instance = self.available_tools[tool_name]
                                # Виконуємо інструмент, передаючи розпарсені аргументи
                                observation = await tool_instance.execute(**function_args)
                            else:
                                observation = f"Помилка: Інструмент '{tool_name}' не знайдено серед доступних."
                        except Exception as tool_error:
                            # Перехоплюємо помилки всередині інструменту (наприклад, syntax error у Python коді)
                            observation = f"Помилка під час виконання інструменту {tool_name}: {str(tool_error)}\nВиправ помилку і спробуй ще раз."
                            
                        self._send_to_kafka(task_id, "observation", observation)
                        
                        messages.append({"role": "tool", "tool_call_id": tc.id, "name": tool_name, "content": str(observation)})
                else:
                    final_answer = msg.content
                    if final_answer:
                        break
            except Exception as e:
                final_answer = f"Error: {str(e)}"
                break
        
        if final_answer:
            self.memory.save_node_result(task_id, node_type, final_answer)
            self._send_to_kafka(task_id, "final_answer", final_answer, status="completed")
            
        return final_answer

```

**File: `engine/tool_generator.py`**
```python
import os
import importlib.util
import sys
import json
from groq import AsyncGroq
from vector_db.tool_registry import ToolRegistry
from tools.base_tool import BaseTool
from typing import Any

class ToolGenerator:
    """
    Генератор нових скілів (інструментів) на льоту.
    Використовує LLM для написання коду та динамічно реєструє його в системі.
    """
    def __init__(self, api_key: str, tool_registry: ToolRegistry):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_registry = tool_registry
        self.custom_tools_dir = os.path.abspath("./workspace/custom_tools")
        
        if not os.path.exists(self.custom_tools_dir):
            os.makedirs(self.custom_tools_dir)
            # Додаємо в sys.path для коректного імпорту
            if self.custom_tools_dir not in sys.path:
                sys.path.append(self.custom_tools_dir)

    async def generate_and_register_tool(self, tool_name: str, task_description: str) -> str:
        """
        Генерує код інструмента через LLM, зберігає його та реєструє в реєстрі.
        """
        print(f"🤖 Генерація нового інструмента: {tool_name} для задачі: {task_description}")
        
        prompt = f"""
Напиши Python-код для нового інструменту (наслідує BaseTool з tools.base_tool). 
Інструмент має називатись {tool_name} і вирішувати задачу: {task_description}.

ВИМОГИ:
1. Використовуй строго: from tools.base_tool import BaseTool
2. Реалізуй async def execute(self, **kwargs).
3. Поверни ТІЛЬКИ чистий Python-код. Жодних пояснень, жодних ```python та markdown-тегів.
4. Весь код має бути в одному файлі.
5. Клас має називатись {tool_name} (з великої літери, CamelCase).
"""
        try:
            # 1. Запит до LLM
            response = await self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            
            code = response.choices[0].message.content.strip()
            # Очищення від можливих markdown тегів (якщо LLM їх все ж додала)
            code = code.replace("```python", "").replace("```", "").strip()

            # 2. Збереження у файл
            file_path = os.path.join(self.custom_tools_dir, f"{tool_name.lower()}.py")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(code)
            
            print(f"💾 Код збережено у {file_path}")

            # 3. Динамічне завантаження модуля
            spec = importlib.util.spec_from_file_location(tool_name, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            # 4. Пошук класу та реєстрація
            # Шукаємо клас, який є підкласом BaseTool (але не сам BaseTool)
            tool_class = None
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if (isinstance(attr, type) and 
                    issubclass(attr, BaseTool) and 
                    attr is not BaseTool):
                    tool_class = attr
                    break
            
            if not tool_class:
                return f"❌ Помилка: У згенерованому коді не знайдено класу, що наслідує BaseTool."

            # Створюємо інстанс та реєструємо
            tool_instance = tool_class()
            self.tool_registry.register_tool(tool_instance)
            
            return f"✅ Інструмент {tool_name} успішно згенеровано, завантажено та зареєстровано!"

        except Exception as e:
            error_msg = f"❌ Критична помилка генерації інструмента {tool_name}: {str(e)}"
            print(error_msg)
            return error_msg

```

**File: `engine/consensus.py`**
```python
import asyncio
from groq import AsyncGroq

class ConsensusEngine:
    """
    Рушій Консиліуму (Triangulation Engine).
    Захищає від галюцинацій шляхом паралельного опитування кількох моделей та синтезу найкращої відповіді Суддею.
    """
    def __init__(self, api_key: str):
        self.client = AsyncGroq(api_key=api_key)
        self.expert_models = [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768"
        ]
        self.judge_model = "llama-3.3-70b-versatile"

    async def _ask_expert(self, model: str, task_prompt: str) -> str:
        """Опитує конкретного експерта."""
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "Ти експерт. Виріши задачу максимально точно."},
                    {"role": "user", "content": task_prompt}
                ],
                temperature=0.4
            )
            return f"--- Відповідь від {model} ---\n{response.choices[0].message.content}"
        except Exception as e:
            return f"--- Відповідь від {model} (Помилка) ---\n{str(e)}"

    async def get_consensus(self, task_prompt: str) -> str:
        """
        Робить паралельно 3 запити, отримує різні варіанти,
        потім Суддя синтезує єдиний ідеальний результат.
        """
        print(f"⚖️ Запуск Консиліуму для задачі: {task_prompt[:50]}...")
        
        # 1. Паралельне опитування експертів
        tasks = [self._ask_expert(model, task_prompt) for model in self.expert_models]
        expert_responses = await asyncio.gather(*tasks)
        combined_responses = "\n\n".join(expert_responses)

        # 2. Синтез Суддею
        judge_prompt = f"""
Ось 3 варіанти вирішення задачі від різних експертів. 
Проаналізуй їх, знайди помилки, об'єднай найкращі ідеї і видай один ідеальний фінальний результат.

Задача: {task_prompt}

Варіанти:
{combined_responses}
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.judge_model,
                messages=[
                    {"role": "system", "content": "Ти Верховний Суддя. Твоя задача - знайти істину та синтезувати ідеальну відповідь на основі думок експертів."},
                    {"role": "user", "content": judge_prompt}
                ],
                temperature=0.2
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"❌ Помилка синтезу Суддею: {str(e)}"

```

**File: `k8s/frontend-deployment.yaml`**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nexus-frontend
  labels:
    app: nexus-frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nexus-frontend
  template:
    metadata:
      labels:
        app: nexus-frontend
    spec:
      containers:
      - name: nexus-frontend
        image: nexus-frontend:latest
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 80
        env:
        - name: VITE_API_BASE_URL
          value: "http://localhost:8000/api/v1" # Configure this in k8s configmap for production

```

**File: `k8s/frontend-service.yaml`**
```yaml
apiVersion: v1
kind: Service
metadata:
  name: nexus-frontend-service
spec:
  type: ClusterIP
  selector:
    app: nexus-frontend
  ports:
    - protocol: TCP
      port: 80
      targetPort: 80

```

**File: `src/index.css`**
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  color-scheme: dark;
}

body {
    background-color: #0A0A0E;
    color: #D1D5DB; /* text-gray-300 */
    margin: 0;
    font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
}

.grid-bg {
    background-image:
        linear-gradient(to right, rgba(255,255,255,0.02) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255,255,255,0.02) 1px, transparent 1px);
    background-size: 40px 40px;
}

.glass-panel {
    background-color: rgba(255, 255, 255, 0.02);
    border-color: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
}

.node-block {
    background-color: rgba(15, 15, 20, 0.8);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
}

/* Custom Scrollbar for dark theme */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.2); }

```

**File: `src/main.jsx`**
```text
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)

```

**File: `src/App.jsx`**
```text
import React, { useEffect } from 'react'
import Sidebar from './components/layout/Sidebar'
import TopTabs from './components/layout/TopTabs'
import CopilotPanel from './components/layout/CopilotPanel'
import MonacoWrapper from './components/editor/MonacoWrapper'
import useStore from './store/useStore'
import FlowCanvas from './components/flow/FlowCanvas'
import { clsx } from 'clsx'

function App() {
  const { activeTab, activeFilePath, notifications } = useStore()

  return (
    <div className="flex h-screen w-full overflow-hidden select-none grid-bg text-sm text-gray-300 relative">
      <Sidebar />
      <div className="flex-1 flex flex-col relative z-0">
        <TopTabs />
        <div className="flex-1 relative overflow-hidden">
          {!activeFilePath ? (
            <div className="absolute inset-0 flex items-center justify-center">
               <span className="text-gray-500">Select a file from the workspace</span>
            </div>
          ) : activeTab === 'code' ? (
            <div className="absolute inset-0 p-4">
              <MonacoWrapper />
            </div>
          ) : (
            <div className="absolute inset-0">
               <FlowCanvas />
            </div>
          )}
        </div>
      </div>
      <CopilotPanel />
      
      {/* Toast Notifications */}
      <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-50 flex flex-col items-center space-y-2 pointer-events-none">
        {notifications.map((n) => (
          <div key={n.id} className={clsx(
            "px-4 py-2 rounded-md shadow-lg font-mono text-xs text-white",
            n.type === 'error' ? "bg-red-500/80 border border-red-400" :
            n.type === 'success' ? "bg-green-500/80 border border-green-400" :
            "bg-blue-500/80 border border-blue-400"
          )}>
             {n.message}
          </div>
        ))}
      </div>
    </div>
  )
}

export default App

```

**File: `src/api/client.js`**
```javascript
import axios from 'axios';
import useStore from '../store/useStore';

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const store = useStore.getState();
    if (error.response) {
      const msg = `API Error: [${error.response.status}] ${error.response.data?.detail || error.message}`;
      console.error(msg);
      store.addNotification(msg, 'error');
    } else {
      console.error('API Error: Network or CORS issue', error.message);
      store.addNotification('Network or CORS issue. Ensure FastAPI is running on port 8000.', 'error');
    }
    return Promise.reject(error);
  }
);

export default apiClient;

```

**File: `src/api/services.js`**
```javascript
import apiClient from './client';

export const WorkspaceAPI = {
  getTree: async () => {
    const response = await apiClient.get('/workspace/tree');
    return response.data;
  },
  getFile: async (path) => {
    const response = await apiClient.get(`/workspace/file`, { params: { path } });
    return response.data;
  },
  updateFile: async (path, content) => {
    const response = await apiClient.put('/workspace/file', { path, content });
    return response.data;
  },
  createFile: async (path, is_folder) => {
    // Assuming the backend expects path and a boolean indicating if it's a folder
    const response = await apiClient.post('/workspace/file', { path, is_folder });
    return response.data;
  },
  deleteFile: async (path) => {
    const response = await apiClient.delete('/workspace/file', { params: { path } });
    return response.data;
  }
};

export const CopilotAPI = {
  chat: async (message, context_file, context_content) => {
    const response = await apiClient.post('/copilot/chat', {
      message,
      context_file,
      context_content
    });
    return response.data;
  }
};

export const WorkflowAPI = {
  execute: async (config_path) => {
    const response = await apiClient.post('/workflow/execute', { config_path });
    return response.data;
  },
  getStatus: async (job_id) => {
    const response = await apiClient.get(`/workflow/status/${job_id}`);
    return response.data;
  }
};

```

**File: `src/components/editor/MonacoWrapper.jsx`**
```text
import React, { useCallback, useRef } from 'react'
import Editor from '@monaco-editor/react'
import useStore from '../../store/useStore'

const MonacoWrapper = () => {
  const { activeFilePath, fileContent, setFileContentLocally, updateActiveFile, syncYamlToGraph } = useStore()
  const timerRef = useRef(null)

  const handleEditorChange = useCallback((value) => {
    if (!activeFilePath) return;
    
    setFileContentLocally(value);
    
    if (timerRef.current) clearTimeout(timerRef.current)
    timerRef.current = setTimeout(() => {
      updateActiveFile(value);
      if (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml')) {
        syncYamlToGraph(value)
      }
    }, 1000)
  }, [activeFilePath, setFileContentLocally, updateActiveFile, syncYamlToGraph])

  if (!activeFilePath) return null;

  const language = activeFilePath.endsWith('.py') ? 'python' : 
                   (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml')) ? 'yaml' : 
                   activeFilePath.endsWith('.js') ? 'javascript' : 'plaintext'

  return (
    <div className="w-full h-full">
      <Editor
        height="100%"
        language={language}
        theme="vs-dark"
        value={fileContent}
        onChange={handleEditorChange}
        options={{
          minimap: { enabled: false },
          fontSize: 14,
          backgroundColor: '#0A0A0E',
          padding: { top: 20 },
          fontFamily: 'JetBrains Mono, Menlo, Monaco, Consolas, "Courier New", monospace',
        }}
        onMount={(editor, monaco) => {
          monaco.editor.defineTheme('nexus-dark', {
            base: 'vs-dark',
            inherit: true,
            rules: [],
            colors: {
              'editor.background': '#0A0A0E',
            }
          })
          monaco.editor.setTheme('nexus-dark')
          
          editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => {
             const value = editor.getValue()
             updateActiveFile(value);
             if (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml')) {
                syncYamlToGraph(value)
             }
          });
        }}
      />
    </div>
  )
}

export default MonacoWrapper

```

**File: `src/components/flow/NodePalette.jsx`**
```text
import React from 'react'

const NodePalette = () => {
  const onDragStart = (event, nodeType) => {
    event.dataTransfer.setData('application/reactflow', nodeType)
    event.dataTransfer.effectAllowed = 'move'
  }

  return (
    <div className="absolute top-20 left-4 z-20 flex flex-col space-y-2 p-2 rounded-xl glass-panel shadow-2xl border-white/[0.05]">
      <div className="text-gray-500 text-[10px] font-bold uppercase tracking-widest mb-1 text-center">Nodes</div>
      
      <div 
        className="cursor-grab hover:bg-white/[0.05] p-2 rounded-lg border border-transparent hover:border-[#10b981]/50 transition-all flex items-center justify-center"
        onDragStart={(event) => onDragStart(event, 'MAIN')} draggable
      >
        <div className="w-8 h-8 rounded-md bg-black/40 border border-[#10b981] flex items-center justify-center">
            <div className="w-3 h-3 bg-[#10b981] rounded-sm"></div>
        </div>
      </div>

      <div 
        className="cursor-grab hover:bg-white/[0.05] p-2 rounded-lg border border-transparent hover:border-[#eab308]/50 transition-all flex items-center justify-center"
        onDragStart={(event) => onDragStart(event, 'SUMMARY')} draggable
      >
        <div className="w-8 h-8 rounded-md bg-black/40 border border-[#eab308] flex items-center justify-center">
             <div className="w-3 h-3 bg-[#eab308] rounded-sm"></div>
        </div>
      </div>

      <div 
        className="cursor-grab hover:bg-white/[0.05] p-2 rounded-lg border border-transparent hover:border-[#ef4444]/50 transition-all flex items-center justify-center"
        onDragStart={(event) => onDragStart(event, 'CRITIC')} draggable
      >
        <div className="w-8 h-8 rounded-md bg-black/40 border border-[#ef4444] flex items-center justify-center">
             <div className="w-3 h-3 bg-[#ef4444] rounded-sm"></div>
        </div>
      </div>

    </div>
  )
}

export default NodePalette

```

**File: `src/components/flow/FlowCanvas.jsx`**
```text
import React, { useCallback, useRef } from 'react'
import ReactFlow, { 
  Background, 
  Controls, 
  Panel,
  ReactFlowProvider
} from 'reactflow'
import 'reactflow/dist/style.css'
import useStore from '../../store/useStore'
import MainNode from './nodes/MainNode'
import SummaryNode from './nodes/SummaryNode'
import CriticNode from './nodes/CriticNode'
import NodePalette from './NodePalette'

const nodeTypes = {
  MAIN: MainNode,
  SUMMARY: SummaryNode,
  CRITIC: CriticNode,
}

const FlowCanvasInner = () => {
  const reactFlowWrapper = useRef(null)
  const { nodes, edges, onNodesChange, onEdgesChange, onConnect, addNode, activeFilePath, syncGraphToYaml, setFileContentLocally, updateActiveFile, executeWorkflow } = useStore()

  const onDragOver = useCallback((event) => {
    event.preventDefault()
    event.dataTransfer.dropEffect = 'move'
  }, [])

  const onDrop = useCallback(
    (event) => {
      event.preventDefault()

      const type = event.dataTransfer.getData('application/reactflow')
      if (typeof type === 'undefined' || !type) return

      const reactFlowBounds = reactFlowWrapper.current.getBoundingClientRect()
      const position = {
        x: event.clientX - reactFlowBounds.left,
        y: event.clientY - reactFlowBounds.top,
      }

      const newNode = {
        id: `node_${type.toLowerCase()}_${Math.random().toString(36).substring(7)}`,
        type,
        position,
        data: { label: `${type}_AGENT`, instruction: 'New node instruction' },
      }

      addNode(newNode)
    },
    [addNode]
  )

  const handleSyncToYaml = useCallback(() => {
    if (!activeFilePath) return;
    const yaml = syncGraphToYaml()
    setFileContentLocally(yaml)
    updateActiveFile(yaml)
  }, [syncGraphToYaml, setFileContentLocally, updateActiveFile, activeFilePath])

  const handleRunFlow = useCallback(() => {
    if (executeWorkflow) {
       executeWorkflow();
    }
  }, [executeWorkflow])

  return (
    <div className="w-full h-full relative" ref={reactFlowWrapper}>
      <div className="absolute inset-0 pointer-events-none flex items-center justify-center opacity-30 z-0">
        <div className="w-[300px] h-[300px] rounded-full border border-white/[0.05] absolute"></div>
        <div className="w-[500px] h-[500px] rounded-full border border-white/[0.05] absolute"></div>
        <div className="w-[700px] h-[700px] rounded-full border border-white/[0.05] absolute"></div>
      </div>

      <NodePalette />

      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
        onDragOver={onDragOver}
        onDrop={onDrop}
        nodeTypes={nodeTypes}
        fitView
        className="z-10"
        deleteKeyCode={['Backspace', 'Delete']}
      >
        <Background color="rgba(255,255,255,0.02)" gap={40} />
        
        <Panel position="top-right" className="m-4">
          <div className="border rounded-lg p-1.5 flex space-x-2 shadow-2xl glass-panel border-white/[0.05]">
            <button className="px-4 py-1.5 bg-white/[0.05] hover:bg-white/[0.1] text-white text-xs font-semibold rounded flex items-center transition-colors border border-white/[0.05]"
                    onClick={handleSyncToYaml}>
              Force Sync YAML
            </button>
            <button className="px-4 py-1.5 bg-[#10b981]/20 hover:bg-[#10b981]/40 text-[#10b981] text-xs font-semibold rounded flex items-center transition-colors border border-[#10b981]/30"
                    onClick={handleRunFlow}>
              <span className="mr-2">▶</span> Run Flow
            </button>
          </div>
        </Panel>
      </ReactFlow>
    </div>
  )
}

const FlowCanvas = () => (
    <ReactFlowProvider>
        <FlowCanvasInner />
    </ReactFlowProvider>
)

export default FlowCanvas

```

**File: `src/components/flow/nodes/CriticNode.jsx`**
```text
import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const CriticNode = ({ data }) => {
  return (
    <div className="border rounded-2xl p-4 transition-all duration-300 cursor-move group node-block"
         style={{ 
           width: 240, 
           borderColor: '#ef4444', 
           boxShadow: '0 0 30px -5px rgba(239,68,68,0.25), inset 0 0 10px -5px rgba(239,68,68,0.12)' 
         }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#ef4444' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#ef4444' }}>Guardrail</div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'EXCEPTION_CHECKER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="flex flex-col gap-2">
          <div className="text-gray-400 leading-snug">
            Validates output against execution rules. Throws exception if memory leak detected.
          </div>
          <div className="flex justify-between items-center text-[10px] font-mono border-t border-white/[0.05] pt-2 mt-1">
            <span className="text-gray-500">Status</span>
            <span className="text-[#ef4444] font-bold">ERROR_CAUGHT</span>
          </div>
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#ef4444' }} />
    </div>
  );
};

export default memo(CriticNode);

```

**File: `src/components/flow/nodes/MainNode.jsx`**
```text
import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const MainNode = ({ data }) => {
  return (
    <div className="border rounded-2xl p-4 transition-all duration-300 cursor-move group hover:border-opacity-50 node-block"
         style={{ width: 250, borderColor: 'rgba(255,255,255,0.05)' }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#10b981' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#10b981' }}>Orchestrator</div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'MAIN_ROUTER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="bg-black/30 p-2 rounded text-gray-300 font-mono text-[11px] border border-white/[0.02]">
          model: {data.model || 'gemini-2.5-flash'}<br/>
          tokens_out: 4096
        </div>
        <div className="flex items-center text-[#10b981] mt-2 bg-[#10b981]/10 px-2 py-1 rounded w-fit border border-[#10b981]/20">
          <span className="w-1.5 h-1.5 rounded-full bg-[#10b981] animate-pulse mr-2"></span>
          Listening...
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#10b981' }} />
    </div>
  );
};

export default memo(MainNode);

```

**File: `src/components/flow/nodes/SummaryNode.jsx`**
```text
import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const SummaryNode = ({ data }) => {
  return (
    <div className="border rounded-2xl p-4 transition-all duration-300 cursor-move group hover:border-opacity-50 node-block"
         style={{ width: 220, borderColor: 'rgba(255,255,255,0.05)' }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#eab308' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#eab308' }}>Reflector</div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'SUMMARY_AGENT'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="text-gray-400">Extracts key insights and compresses context.</div>
        <div className="mt-2 text-[10px] font-mono text-gray-500 bg-white/[0.02] p-1.5 rounded border border-white/[0.05]">
          mode: &gt;attentive
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#eab308' }} />
    </div>
  );
};

export default memo(SummaryNode);

```

**File: `src/components/layout/CopilotPanel.jsx`**
```text
import React, { useState, useRef, useEffect } from 'react'
import { Send } from 'lucide-react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'

const CopilotPanel = () => {
  const { messages, sendMessage, isThinking } = useStore()
  const [input, setInput] = useState('')
  const historyRef = useRef(null)

  useEffect(() => {
    if (historyRef.current) {
      historyRef.current.scrollTop = historyRef.current.scrollHeight
    }
  }, [messages, isThinking])

  const handleSend = () => {
    if (!input.trim() || isThinking) return
    sendMessage(input)
    setInput('')
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <div className="w-[340px] flex flex-col border-l z-20 shadow-[-10px_0_30px_rgba(0,0,0,0.5)] glass-panel border-white/[0.05]">
      {/* Agent Header */}
      <div className="p-6 border-b border-white/[0.05] flex items-center space-x-4 bg-black/20">
        <div className="relative">
          <svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" className="filter drop-shadow-[0_0_12px_#3b82f6]">
            <path d="M12 2L20.6603 7V17L12 22L3.33975 17V7L12 2Z" fill="#3b82f6" fillOpacity="0.1" stroke="#3b82f6" strokeWidth="1.5"/>
          </svg>
        </div>
        <div>
          <div className="text-white font-bold tracking-widest text-sm">NEXUS COPILOT</div>
          <div className="text-gray-400 text-[10px] flex items-center mt-1">
            <span className="w-1.5 h-1.5 rounded-full bg-green-500 mr-1.5"></span> Online
          </div>
        </div>
      </div>

      {/* Chat History */}
      <div ref={historyRef} className="flex-1 overflow-y-auto p-6 space-y-6">
        {messages.map((msg, idx) => (
          <div key={idx} className={clsx("flex flex-col", msg.role === 'user' ? "items-end" : "items-start")}>
            <div className={clsx("text-[10px] text-gray-500 mb-1", msg.role === 'user' ? "pr-1" : "pl-1")}>
              {msg.role === 'user' ? 'YOU' : 'COPILOT'}
            </div>
            <div className={clsx(
              "max-w-[90%] rounded-xl p-3.5 text-[13px] leading-relaxed shadow-lg backdrop-blur-md border",
              msg.role === 'user' ? "bg-white/[0.05] border-white/10 text-white rounded-tr-sm" : "bg-[#3b82f6]/10 border-[#3b82f6]/20 text-blue-50 rounded-tl-sm"
            )}>
              {msg.text}
            </div>
          </div>
        ))}
        {isThinking && (
          <div className="flex items-start">
            <div className="bg-[#3b82f6]/10 border border-[#3b82f6]/20 rounded-xl rounded-tl-sm p-3 flex space-x-1.5">
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce"></div>
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
            </div>
          </div>
        )}
      </div>

      {/* Chat Input */}
      <div className="p-4 bg-black/20 border-t border-white/[0.05]">
        <div className="bg-[#0A0A0E] rounded-xl p-1 flex items-end border border-white/10 focus-within:border-[#3b82f6]/50 focus-within:shadow-[0_0_15px_rgba(59,130,246,0.15)] transition-all">
          <textarea
            rows={2}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask copilot to generate a node..."
            className="bg-transparent border-none outline-none text-white text-[13px] flex-1 placeholder-gray-600 p-3 resize-none font-sans"
          ></textarea>
          <button 
            onClick={handleSend}
            disabled={isThinking || !input.trim()}
            className="m-1.5 w-8 h-8 rounded-lg bg-white/[0.05] flex shrink-0 items-center justify-center hover:bg-[#3b82f6] hover:text-white transition-all disabled:opacity-50 text-gray-400"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  )
}

export default CopilotPanel

```

**File: `src/components/layout/Sidebar.jsx`**
```text
import React, { useEffect } from 'react'
import { Folder, FileText, Plus, Trash2 } from 'lucide-react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'

const Sidebar = () => {
  const { activeTab, setActiveTab, tree, activeFilePath, setActiveFile, createFile, deleteFile, fetchWorkspace } = useStore()

  useEffect(() => {
    fetchWorkspace()
  }, [fetchWorkspace])

  const renderFileTree = (nodes, currentPath = '') => {
    return nodes.map(item => {
      const itemPath = currentPath ? `${currentPath}/${item.name}` : item.name;
      
      return (
        <div key={itemPath} className="pl-4">
          {item.type === 'dir' || item.type === 'folder' ? (
            <div className="group mt-2 mb-1">
              <div className="flex items-center justify-between">
                <div className="flex items-center text-gray-400">
                  <Folder className="w-4 h-4 mr-2 text-gray-500" />
                  {item.name}
                </div>
                <div className="hidden group-hover:flex items-center space-x-1 pr-2">
                  <button onClick={() => createFile(prompt('New file name:'), false)} className="text-gray-500 hover:text-white"><Plus className="w-3 h-3" /></button>
                  <button onClick={() => deleteFile(itemPath)} className="text-gray-500 hover:text-red-400"><Trash2 className="w-3 h-3" /></button>
                </div>
              </div>
              <div className="border-l border-white/[0.05] ml-2">
                 {renderFileTree(item.children || [], itemPath)}
              </div>
            </div>
          ) : (
            <div 
              onClick={() => setActiveFile(itemPath)}
              className={clsx(
                "flex items-center justify-between group cursor-pointer py-1 px-2 rounded-md transition-colors -ml-2",
                activeFilePath === itemPath ? "bg-white/[0.05] text-white" : "text-gray-500 hover:text-white"
              )}
            >
              <div className="flex items-center">
                <FileText className="w-4 h-4 mr-2 text-gray-600" />
                {item.name}
              </div>
              <button onClick={(e) => { e.stopPropagation(); deleteFile(itemPath); }} className="hidden group-hover:block text-gray-500 hover:text-red-400 pr-2">
                <Trash2 className="w-3 h-3" />
              </button>
            </div>
          )}
        </div>
      )
    })
  }

  return (
    <div className="w-64 flex flex-col border-r z-10 glass-panel border-white/[0.05]">
      {/* Brand / Logo Area */}
      <div className="p-6 border-b border-white/[0.05]">
        <div className="text-white font-semibold tracking-wide flex items-center">
          <span className="w-2 h-2 rounded-full bg-[#ef4444] shadow-[0_0_8px_#ef4444] mr-3 animate-pulse"></span>
          NEXUS IDE
        </div>
      </div>

      {/* Project Files */}
      <div className="p-4 flex-1 overflow-y-auto">
        <div className="flex items-center justify-between mb-4">
          <div className="text-gray-500 text-[10px] font-bold uppercase tracking-widest">Workspace</div>
          <button onClick={() => createFile(prompt('New root folder name:'), true)} className="text-gray-500 hover:text-white">
            <Plus className="w-3 h-3" />
          </button>
        </div>
        <div className="space-y-1 font-mono text-[13px] -ml-4">
          {renderFileTree(tree)}
        </div>
      </div>
    </div>
  )
}

export default Sidebar

```

**File: `src/components/layout/TopTabs.jsx`**
```text
import React from 'react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'

const TopTabs = () => {
  const { activeTab, setActiveTab, activeFilePath } = useStore()
  
  const fileName = activeFilePath ? activeFilePath.split('/').pop() : null;

  return (
    <div className="flex border-b border-white/[0.05] text-[13px] z-20 glass-panel">
      {fileName ? (
        <div 
          onClick={() => setActiveTab(activeTab === 'graph' ? 'code' : 'graph')}
          className={clsx(
            "px-6 py-4 cursor-pointer flex items-center font-mono border-b-2 transition-all",
            "border-[#10b981] text-white bg-white/[0.02]"
          )}
        >
          <span className="text-green-400 mr-2 text-lg leading-none">󰛠</span> {fileName} ({activeTab.toUpperCase()})
        </div>
      ) : (
        <div className="px-6 py-4 flex items-center font-mono text-gray-500">
          No file selected
        </div>
      )}
    </div>
  )
}

export default TopTabs

```

**File: `src/store/useStore.js`**
```javascript
import { create } from 'zustand'
import { applyNodeChanges, applyEdgeChanges, addEdge } from 'reactflow'
import yaml from 'js-yaml'
import { WorkspaceAPI, CopilotAPI, WorkflowAPI } from '../api/services'

const useStore = create((set, get) => ({
  // UI State
  activeTab: 'graph',
  setActiveTab: (tab) => set({ activeTab: tab }),

  // Notifications
  notifications: [],
  addNotification: (message, type = 'error') => {
    const id = Date.now();
    set((state) => ({ notifications: [...state.notifications, { id, message, type }] }));
    setTimeout(() => {
      set((state) => ({ notifications: state.notifications.filter(n => n.id !== id) }));
    }, 4000);
  },

  // File System State (REST Backed)
  tree: [],
  activeFilePath: null,
  fileContent: '',
  
  fetchWorkspace: async () => {
    try {
      const tree = await WorkspaceAPI.getTree();
      set({ tree: tree || [] });
    } catch (e) {
      console.error("Failed to fetch workspace", e);
      set({ tree: [] }); // Graceful degradation
    }
  },

  setActiveFile: async (path) => {
    set({ activeFilePath: path });
    try {
      const data = await WorkspaceAPI.getFile(path);
      set({ fileContent: data.content });
      if (path.endsWith('.yaml') || path.endsWith('.yml')) {
        get().syncYamlToGraph(data.content);
        set({ activeTab: 'graph' });
      } else {
        set({ activeTab: 'code' });
      }
    } catch (e) {
      console.error("Failed to fetch file", e);
    }
  },

  setFileContentLocally: (content) => {
    set({ fileContent: content });
  },

  updateActiveFile: async (content) => {
    const { activeFilePath } = get();
    if (!activeFilePath) return;
    try {
      await WorkspaceAPI.updateFile(activeFilePath, content);
      console.log(`Saved ${activeFilePath}`);
    } catch (e) {
      console.error("Failed to update file", e);
    }
  },

  createFile: async (path, isFolder) => {
    try {
      await WorkspaceAPI.createFile(path, isFolder);
      await get().fetchWorkspace();
    } catch (e) {
      console.error("Failed to create", e);
    }
  },

  deleteFile: async (path) => {
    try {
      await WorkspaceAPI.deleteFile(path);
      if (get().activeFilePath === path || get().activeFilePath?.startsWith(path + '/')) {
         set({ activeFilePath: null, fileContent: '' });
      }
      await get().fetchWorkspace();
    } catch (e) {
      console.error("Failed to delete", e);
    }
  },

  // Graph State
  nodes: [],
  edges: [],
  onNodesChange: (changes) => {
    set({
      nodes: applyNodeChanges(changes, get().nodes),
    })
    get().triggerAutoSync()
  },
  onEdgesChange: (changes) => {
    set({
      edges: applyEdgeChanges(changes, get().edges),
    })
    get().triggerAutoSync()
  },
  onConnect: (connection) => {
    set({
      edges: addEdge({ ...connection, animated: true, style: { stroke: connection.source.includes('main') ? '#ef4444' : '#eab308', strokeWidth: 1.5 } }, get().edges),
    })
    get().triggerAutoSync()
  },
  addNode: (node) => {
    set({ nodes: [...get().nodes, node] })
    get().triggerAutoSync()
  },
  
  triggerAutoSync: () => {
     const { activeFilePath, syncGraphToYaml } = get()
     if (activeFilePath && (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml'))) {
       const yamlOutput = syncGraphToYaml()
       get().setFileContentLocally(yamlOutput)
       get().updateActiveFile(yamlOutput)
     }
  },

  setNodes: (nodes) => set({ nodes }),
  setEdges: (edges) => set({ edges }),

  // Workflow Execution State
  currentJobId: null,
  isWorkflowRunning: false,
  pollIntervalId: null,

  executeWorkflow: async () => {
    const { activeFilePath } = get();
    if (!activeFilePath || !(activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml'))) {
      get().addNotification("Please select a YAML workflow file first.", 'warning');
      return;
    }
    
    try {
      const response = await WorkflowAPI.execute(activeFilePath);
      set({ currentJobId: response.job_id, isWorkflowRunning: true });

      if (get().pollIntervalId) {
        clearInterval(get().pollIntervalId);
      }

      const intervalId = setInterval(async () => {
        try {
          const statusData = await WorkflowAPI.getStatus(response.job_id);
          
          if (statusData.active_nodes) {
             set((state) => ({
                 nodes: state.nodes.map(n => ({
                    ...n,
                    data: {
                       ...n.data,
                       status: statusData.active_nodes.includes(n.id) ? 'running' : 'idle'
                    }
                 }))
             }))
          }

          if (statusData.status === 'completed' || statusData.status === 'failed') {
             clearInterval(get().pollIntervalId);
             set({ isWorkflowRunning: false, pollIntervalId: null });
             if (statusData.status === 'failed') {
                get().addNotification("Workflow execution failed.", "error");
             } else {
                get().addNotification("Workflow completed successfully.", "success");
             }
             
             set((state) => ({
                 nodes: state.nodes.map(n => ({ ...n, data: { ...n.data, status: 'idle' } }))
             }))
          }
        } catch (pollErr) {
           clearInterval(get().pollIntervalId);
           set({ isWorkflowRunning: false, pollIntervalId: null });
        }
      }, 1500);

      set({ pollIntervalId: intervalId });
    } catch (e) {
      console.error("Failed to execute workflow", e);
    }
  },

  // Chat State
  messages: [
    { role: 'model', text: 'Систему ініціалізовано (REST). Граф готовий до роботи.' }
  ],
  isThinking: false,

  sendMessage: async (text) => {
    set((state) => ({ 
      messages: [...state.messages, { role: 'user', text }],
      isThinking: true 
    }))

    try {
      const { activeFilePath, fileContent } = get();
      const response = await CopilotAPI.chat(text, activeFilePath || "", fileContent);
      set((state) => ({
        messages: [...state.messages, { role: 'model', text: response.text || response }],
        isThinking: false
      }))
    } catch (e) {
      set((state) => ({
        messages: [...state.messages, { role: 'model', text: 'Помилка з\'єднання з сервером Copilot.' }],
        isThinking: false
      }))
    }
  },

  // Sync Logic
  syncYamlToGraph: (yamlString) => {
    try {
      const data = yaml.load(yamlString)
      if (!data || typeof data !== 'object') return

      const newNodes = (data.nodes || []).map((node, index) => ({
        id: node.id,
        type: node.type || 'MAIN',
        position: node.position || { x: index * 300 + 100, y: 150 },
        data: { 
          label: node.id,
          model: node.model_config?.model || 'gemini-2.5-flash',
          instruction: node.instruction || ''
        },
      }))

      const newEdges = (data.edges || []).map((edge, index) => ({
        id: `e-${edge.source}-${edge.target}-${index}`,
        source: edge.source,
        target: edge.target,
        animated: true,
        style: { stroke: edge.source.includes('main') ? '#ef4444' : '#eab308', strokeWidth: 1.5 },
      }))

      set({ nodes: newNodes, edges: newEdges })
    } catch (e) {
      console.warn('YAML Parse Error (Graph sync paused until fixed):', e.message)
    }
  },

  syncGraphToYaml: () => {
    const { nodes, edges } = get()
    const cleanNodes = nodes.map(n => ({
      id: n.id,
      type: n.type,
      position: n.position,
      instruction: n.data.instruction,
      model_config: {
        model: n.data.model
      }
    }))
    const cleanEdges = edges.map(e => ({
      source: e.source,
      target: e.target
    }))
    
    const output = {
      name: 'agent_pipeline',
      nodes: cleanNodes,
      edges: cleanEdges
    }
    
    return yaml.dump(output)
  }
}))

export default useStore

```

**File: `backend/logger.py`**
```python
import logging
import json
import os
from datetime import datetime
from typing import Any, Dict, Optional

class EventLogger:
    """
    Centralized logger for NEXUS IDE events.
    Supports file logging and console output with structured formatting.
    """
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Setup standard logging
        self.logger = logging.getLogger("NexusEventLogger")
        self.logger.setLevel(logging.INFO)
        
        # Prevent duplicate handlers if re-initialized
        if not self.logger.handlers:
            # Console Handler
            console_handler = logging.StreamHandler()
            console_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)s | %(message)s'
            )
            console_handler.setFormatter(console_formatter)
            self.logger.addHandler(console_handler)
            
            # File Handler (Main Log)
            file_handler = logging.FileHandler(
                os.path.join(self.log_dir, "nexus_events.log"),
                encoding="utf-8"
            )
            file_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)s | %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)

    def _format_event(self, category: str, action: str, details: Optional[Dict[str, Any]] = None) -> str:
        event_data = {
            "timestamp": datetime.now().isoformat(),
            "category": category,
            "action": action,
            "details": details or {}
        }
        return json.dumps(event_data, ensure_ascii=False)

    def log_event(self, category: str, action: str, details: Optional[Dict[str, Any]] = None, level: int = logging.INFO):
        """Generic event logger"""
        message = self._format_event(category, action, details)
        self.logger.log(level, message)

    def log_fs_event(self, action: str, path: str, success: bool = True, error: Optional[str] = None):
        """Helper for File System events"""
        details = {"path": path, "success": success}
        if error:
            details["error"] = error
        self.log_event("FS", action, details, logging.INFO if success else logging.ERROR)

    def log_api_event(self, method: str, endpoint: str, status_code: int, details: Optional[Dict[str, Any]] = None):
        """Helper for API Request events"""
        details = details or {}
        details.update({"method": method, "endpoint": endpoint, "status_code": status_code})
        self.log_event("API", f"{method} {endpoint}", details)

    def log_workflow_event(self, action: str, job_id: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        """Helper for Workflow execution events"""
        details = details or {}
        if job_id:
            details["job_id"] = job_id
        self.log_event("WORKFLOW", action, details)

    def log_error(self, context: str, error: Exception, details: Optional[Dict[str, Any]] = None):
        """Helper for general error logging"""
        details = details or {}
        details.update({"error_type": type(error).__name__, "error_msg": str(error)})
        self.log_event("ERROR", context, details, logging.ERROR)

# Global instance
nexus_logger = EventLogger()

```

**File: `backend/models.py`**
```python
from pydantic import BaseModel
from typing import List

class AgentConfig(BaseModel):
    llm_model: str
    system_prompt: str
    temperature: float
    max_steps: int

class AgentModel(BaseModel):
    agent_id: str
    name: str
    status: str
    config: AgentConfig
    skills: List[str]
    inputs: List[str]
    outputs: List[str]

```

**File: `backend/kafka_producer.py`**
```python
import json
import logging
from confluent_kafka import Producer

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Kafka configuration
conf = {
    'bootstrap.servers': 'localhost:9092',
    'client.id': 'nexus-orchestrator'
}

# Initialize producer
try:
    producer = Producer(conf)
except Exception as e:
    logger.error(f"Failed to initialize Kafka producer: {e}")
    producer = None

def delivery_report(err, msg):
    if err is not None:
        logger.error(f"Message delivery failed: {err}")
    else:
        logger.info(f"Message delivered to {msg.topic()} [{msg.partition()}]")

def emit_event(event_type: str, agent_id: str):
    if producer is None:
        logger.warning(f"Kafka producer not initialized. Skipping event: {event_type} for {agent_id}")
        return

    payload = {
        "event": event_type,
        "agent_id": agent_id
    }
    
    try:
        producer.produce(
            'agent_events', 
            key=agent_id, 
            value=json.dumps(payload), 
            callback=delivery_report
        )
        producer.flush()
    except Exception as e:
        logger.error(f"Error emitting Kafka event: {e}")

```

**File: `backend/main.py`**
```python
import os
import shutil
from typing import List, Optional
from fastapi import FastAPI, HTTPException, status, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from kafka_producer import emit_event
from logger import nexus_logger
import time

app = FastAPI(title="NEXUS IDE Orchestrator Backend")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware for request logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    
    nexus_logger.log_api_event(
        method=request.method,
        endpoint=str(request.url.path),
        status_code=response.status_code,
        details={"duration_ms": round(duration * 1000, 2)}
    )
    return response

WORKSPACE_DIR = "./workspace"
os.makedirs(WORKSPACE_DIR, exist_ok=True)

# --- Models ---

class FileUpdate(BaseModel):
    path: str
    content: str

class FileCreate(BaseModel):
    path: str
    is_folder: bool = False

class ChatRequest(BaseModel):
    message: str
    context_file: Optional[str] = None
    context_content: Optional[str] = None

class WorkflowExecute(BaseModel):
    config_path: str

# --- Helpers ---

def get_safe_path(path: str) -> str:
    # Ensure path is relative and within workspace
    base_dir = os.path.abspath(WORKSPACE_DIR)
    safe_path = os.path.abspath(os.path.join(base_dir, path.lstrip("/").lstrip("\\")))
    if not safe_path.startswith(base_dir):
         nexus_logger.log_fs_event("ACCESS_DENIED", path, success=False, error="Path outside workspace")
         raise HTTPException(status_code=403, detail="Access denied")
    return safe_path

def build_tree(path: str):
    tree = []
    try:
        for entry in os.scandir(path):
            if entry.name == ".git" or entry.name == "__pycache__":
                continue
            item = {"name": entry.name}
            if entry.is_dir():
                item["type"] = "dir"
                item["children"] = build_tree(entry.path)
            else:
                item["type"] = "file"
            tree.append(item)
    except Exception as e:
        nexus_logger.log_error("BUILD_TREE", e, {"path": path})
    return tree

# --- Workspace API ---

@app.get("/api/v1/workspace/tree")
async def get_workspace_tree():
    return build_tree(WORKSPACE_DIR)

@app.get("/api/v1/workspace/file")
async def get_file(path: str = Query(...)):
    safe_path = get_safe_path(path)
    if not os.path.exists(safe_path) or os.path.isdir(safe_path):
        nexus_logger.log_fs_event("READ", path, success=False, error="File not found")
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        with open(safe_path, "r", encoding="utf-8") as f:
            content = f.read()
            nexus_logger.log_fs_event("READ", path, success=True)
            return {"content": content}
    except Exception as e:
        nexus_logger.log_error("READ_FILE", e, {"path": path})
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/api/v1/workspace/file")
async def update_file(data: FileUpdate):
    safe_path = get_safe_path(data.path)
    try:
        os.makedirs(os.path.dirname(safe_path), exist_ok=True)
        with open(safe_path, "w", encoding="utf-8") as f:
            f.write(data.content)
        nexus_logger.log_fs_event("UPDATE", data.path, success=True)
        return {"detail": "File updated"}
    except Exception as e:
        nexus_logger.log_fs_event("UPDATE", data.path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/workspace/file")
async def create_file(data: FileCreate):
    safe_path = get_safe_path(data.path)
    try:
        if data.is_folder:
            os.makedirs(safe_path, exist_ok=True)
            nexus_logger.log_fs_event("CREATE_DIR", data.path, success=True)
        else:
            os.makedirs(os.path.dirname(safe_path), exist_ok=True)
            with open(safe_path, "a") as f:
                pass
            nexus_logger.log_fs_event("CREATE_FILE", data.path, success=True)
        return {"detail": "Created"}
    except Exception as e:
        nexus_logger.log_fs_event("CREATE", data.path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/v1/workspace/file")
async def delete_file(path: str = Query(...)):
    safe_path = get_safe_path(path)
    if not os.path.exists(safe_path):
        nexus_logger.log_fs_event("DELETE", path, success=False, error="Not found")
        raise HTTPException(status_code=404, detail="Not found")
    
    try:
        if os.path.isdir(safe_path):
            shutil.rmtree(safe_path)
        else:
            os.remove(safe_path)
        nexus_logger.log_fs_event("DELETE", path, success=True)
        return {"detail": "Deleted"}
    except Exception as e:
        nexus_logger.log_fs_event("DELETE", path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

# --- Copilot API ---

@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    nexus_logger.log_event("COPILOT", "CHAT_REQUEST", {"context_file": data.context_file})
    return {"text": "This is a mock AI response. I see you are working on " + (data.context_file or "nothing specific") + "."}

# --- Workflow API ---

@app.post("/api/v1/workflow/execute")
async def execute_workflow(data: WorkflowExecute):
    job_id = "mock-job-123"
    nexus_logger.log_workflow_event("START", job_id, {"config": data.config_path})
    try:
        emit_event("workflow_started", data.config_path)
        return {"job_id": job_id}
    except Exception as e:
        nexus_logger.log_error("WORKFLOW_TRIGGER", e, {"config": data.config_path})
        raise HTTPException(status_code=500, detail="Failed to trigger workflow")

@app.get("/api/v1/workflow/status/{job_id}")
async def get_workflow_status(job_id: str):
    nexus_logger.log_workflow_event("STATUS_CHECK", job_id)
    return {
        "status": "completed", 
        "active_nodes": [],
        "job_id": job_id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```
