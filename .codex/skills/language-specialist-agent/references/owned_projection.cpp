#include <cassert>
#include <string>
#include <string_view>

std::string project_prefix(std::string_view source) {
    return std::string(source.substr(0, 3));
}

int main() {
    std::string owner = "abcdef";
    const auto prefix = project_prefix(owner);
    owner.assign(1000, 'q');
    assert(prefix == "abc");
    assert(project_prefix("") == "");
}
