# Table of Content

| #     | Topics                                    |
|-------|-------------------------------------------|
| 1     | [Installing Ollama](#installing-ollama)   |
| 2     | []()|
| 3     | []()|
| 4     | []()|
| 5     | []()|
| 6     | []()|
| 7     | []()|
| 8     | []()|
| 9     | []()|
| 10    | []()|
| 11    | []()|

--------------------------

## Installing Ollama

1. Download Ollama runner from [Ollama Runner for Windows](https://ollama.com/download)
2. Install Ollama
   1. Installing in windows 11 may be blocked because of `smart app control`. Go to [Toggling Smart App Control](#toggling-smart-app-control) to toggle this setting.


#### Toggling Smart App Control
1. Turn off:
   - Go to windows and search for `smart app control`
   - Open it and turn it off, this will allow you you to install required softwares
2. Turn On:
    - Go to windows and open `registry editor` in administrator mode
    - Go to `Computer\HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\CI\Policy`
    - Open `VerifiedAndReputablePolicyState` and change **data value to 1**