import os

from conan             import ConanFile
from conan.tools.files import copy
from conan.tools.cmake import CMake, cmake_layout

class Conan(ConanFile):
    name            = "adc"
    version         = "1.5"
    user            = "ssitkowx"
    channel         = "stable"
    license         = "freeware"
    repoUrl         = "https://github.com/ssitkowx"
    url             = repoUrl + '/' + name + '.git'
    description     = "General class for gpio"
    settings        = "os", "compiler", "build_type", "arch"
    options         = { "shared": [True, False] }
    default_options = { "shared": False         }
    generators      = "CMakeDeps", "CMakeToolchain"
    author          = "sylsit"
    requires        = ["gtest/1.18.0", "utils/1.5@ssitkowx/stable"]

    def layout (self):
        cmake_layout(self)

    def build (self):
        if self.settings.os == 'Linux' and self.settings.compiler == 'gcc':
            cmake = CMake   (self)
            cmake.configure ()
            cmake.build     ()
        else:
            raise Exception ('Unsupported platform or compiler')

    def package (self):
        copy (self, '*.h'  , src = os.path.join (self.source_folder, "Project"), dst = os.path.join (self.package_folder, "include"), keep_path = False)
        copy (self, '*.hpp', src = os.path.join (self.source_folder, "Project"), dst = os.path.join (self.package_folder, "include"), keep_path = False)
        copy (self, '*.hxx', src = os.path.join (self.source_folder, "Project"), dst = os.path.join (self.package_folder, "include"), keep_path = False)
        copy (self, '*.a'  , src = self.build_folder                           , dst = os.path.join (self.package_folder, "lib")    , keep_path = False)

    def package_info (self):
        self.cpp_info.libs = ["adc"]

    def export_sources (self):
        sourcePath = self.recipe_folder

        copy (self, "CMakeLists.txt", sourcePath, self.export_sources_folder)
        copy (self, "Tests/*.hpp"   , sourcePath, self.export_sources_folder)
        copy (self, "Tests/*.hxx"   , sourcePath, self.export_sources_folder)
        copy (self, "Tests/*.cxx"   , sourcePath, self.export_sources_folder)
        copy (self, "Project/*.h"   , sourcePath, self.export_sources_folder)
        copy (self, "Project/*.hpp" , sourcePath, self.export_sources_folder)
        copy (self, "Project/*.cpp" , sourcePath, self.export_sources_folder)
